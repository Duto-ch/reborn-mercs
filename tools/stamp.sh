#!/bin/sh
# 공개 주소로 내보낼 때만 쓴다(pages.yml). GitHub Pages는 파일을 10분 동안 브라우저에 묵혀 두어서, 새로고침해도 예전 js가 섞인다.
# js와 css 주소에 버전을 붙이고, 나머지 파일은 받을 때마다 바뀌었는지 묻게 한다. sh tools/stamp.sh <폴더> <버전>
set -e
sed -i -E "s#(from|import) '(\./[a-z]+\.js)'#\1 '\2?v=$2'#" "$1"/js/*.js
sed -i -E "s#(\./style\.css|\./js/main\.js)\"#\1?v=$2\"#; s#<script type=\"module\"#<script>{ const f = fetch; window.fetch = (u, o) => f(u, { cache: 'no-cache', ...o }); }</script>\n&#" "$1/index.html"
# 하나라도 빠지면 같은 모듈이 두 번 실려 게임이 깨진다
! grep -nE "from '\./[a-z]+\.js'" "$1"/js/*.js
[ "$(grep -c "?v=$2" "$1/index.html")" = 2 ] && grep -q "cache: 'no-cache'" "$1/index.html"
