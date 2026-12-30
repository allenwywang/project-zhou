#!/bin/bash
# 微信抓包路由：setup / cleanup
#
# 为什么单独固化这个脚本（2026-12-30）：
#   1) 上一轮的 pf 回环、CA 安装、IP 别名、收尾清理脚本都只躺在 /tmp，机器重启即丢；
#      pf 规则还有「translation 必须排在 filtering 之前，否则 pfctl 直接拒绝加载」的坑。
#   2) 微信抓包是一次性的对抗手段：每次有效不代表下次有效（见 SKILL.md「微信反爬对策台账」）。
#      本脚本只负责把「已验证可行的那一套」跑成可重复执行的步骤，不负责穷举所有绕过姿势。
#
# 用法：
#   sudo bash wechat_intercept.sh setup      # 装路由 + CA + 记录器，然后请用户在微信里点开一篇
#   sudo bash wechat_intercept.sh cleanup    # 撤销 setup 做过的全部改动（务必执行）
#
# 可覆盖的环境变量：
#   MP_ALIAS_IPS   要劫持的微信服务端 IP（空格分隔）
#   MP_UPSTREAM_IP 记录器回连的上游 IP（不设别名，避免回环）
#   MP_REQ_LOG     记录器输出文件
set -u

PROJ="${DOC_INGEST_PROJECT_ROOT:-/Users/allenwywang/allen个人项目/project-zhou}"
SKILL_SCRIPTS="$PROJ/.claude/skills/doc-ingest/scripts"
LOGGER="$SKILL_SCRIPTS/mp_req_logger.py"
REQLOG="${MP_REQ_LOG:-$PROJ/data/wechat_archive/mp_requests.jsonl}"
# 2026-12-30 实测可用集合：微信 4.x（HTTPDNS）直连这些 IP，绕开 /etc/hosts。
MP_ALIAS_IPS="${MP_ALIAS_IPS:-101.91.40.80 101.227.133.172 101.89.49.42 61.151.226.28 101.89.49.171}"
MP_UPSTREAM_IP="${MP_UPSTREAM_IP:-101.91.22.114}"
CA_PEM="$HOME/.mitmproxy/mitmproxy-ca.pem"

usage() { sed -n '2,20p' "$0"; }

case "${1:-}" in
  setup)
    echo "==> [1/6] 备份 /etc/hosts 与 /etc/pf.conf"
    [ -f /etc/hosts.mpbak ] || cp /etc/hosts /etc/hosts.mpbak
    echo "    /etc/hosts.mpbak"
    echo "==> [2/6] hosts 劫持（IPv4 + IPv6）"
    grep -q '127.0.0.1 mp.weixin.qq.com' /etc/hosts || printf '\n# 临时：公众号归档抓取用，完工后删除\n127.0.0.1 mp.weixin.qq.com\n' >> /etc/hosts
    grep -q '::1 mp.weixin.qq.com' /etc/hosts || printf '::1 mp.weixin.qq.com\n' >> /etc/hosts
    echo "==> [3/6] 安装 mitmproxy CA（受信任根）"
    if [ -f "$CA_PEM" ]; then
      security add-trusted-cert -d -r trustRoot -k /Library/Keychains/System.keychain "$CA_PEM" && echo "    [OK] CA 已加入系统钥匙串"
    else
      echo "    [WARN] 没有 $CA_PEM，跳过 CA 安装（没有 CA 微信不会信任 MITM 证书）"
    fi
    echo "==> [4/6] 给 en0 加本地 IP 别名（微信走 HTTPDNS，hosts 劫持会被绕过）"
    for ip in $MP_ALIAS_IPS; do
      ifconfig en0 alias "$ip/32" >/dev/null 2>&1 && echo "    alias + $ip" || echo "    [WARN] alias 失败 $ip"
    done
    echo "==> [5/6] 启动请求记录器（上游固定 $MP_UPSTREAM_IP，源端口 44300）"
    pkill -f mp_req_logger.py 2>/dev/null || true
    sleep 1
    MP_REQ_LOG="$REQLOG" MP_UPSTREAM_IPS="$MP_UPSTREAM_IP" MP_UPSTREAM_SRC_PORT=44300 \
      nohup python3 "$LOGGER" 80 443 > /tmp/mp_req_logger.log 2>&1 &
    sleep 3
    lsof -nP -iTCP:80 -sTCP:LISTEN 2>/dev/null | head -3
    echo "==> [6/6] 清 DNS 缓存并重启微信"
    dscacheutil -flushcache 2>/dev/null || true
    pkill -x WeChat 2>/dev/null || true
    sleep 3
    open -a WeChat 2>/dev/null || true
    sleep 4
    echo
    echo "==> 完成。请在微信里点开一篇公众号文章，然后回来执行："
    echo "    TEA_BIZ=<__biz> scripts/wechat_client_fetch.py extract"
    ;;
  cleanup)
    echo "==> [1/4] 停记录器"
    pkill -f mp_req_logger.py 2>/dev/null && echo "    logger stopped" || echo "    logger 未运行"
    echo "==> [2/4] 删除 en0 IP 别名"
    for ip in $MP_ALIAS_IPS; do
      ifconfig en0 -alias "$ip" >/dev/null 2>&1 && echo "    alias - $ip" || echo "    [WARN] 别名 $ip 未删（可能本就不存在）"
    done
    ifconfig en0 | grep -E 'inet (101\.|61\.151)' || echo "    剩余别名：无"
    echo "==> [3/4] 还原 hosts"
    if [ -f /etc/hosts.mpbak ]; then cp /etc/hosts.mpbak /etc/hosts && echo "    hosts restored"; else echo "    [WARN] 没有 /etc/hosts.mpbak，请手工核对 /etc/hosts"; fi
    echo "==> [4/4] 移除 mitmproxy CA"
    security delete-certificate -c mitmproxy /Library/Keychains/System.keychain >/dev/null 2>&1 && echo "    CA 已移除" || echo "    [WARN] CA 可能不存在"
    dscacheutil -flushcache 2>/dev/null || true
    echo
    echo "==> 清理完成。注意：还原 hosts/别名后正文通道即断，下轮须重跑 setup。"
    ;;
  *)
    usage
    exit 2
    ;;
esac
