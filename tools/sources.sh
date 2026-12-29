#!/bin/sh
# 그림 재료로 쓰는 저장소 둘을 정해 둔 커밋으로 받는다(읽기만 한다). 그림을 다시 구울 때만 필요하다.
set -e
cd "$(dirname "$0")/.." && mkdir -p .sources && cd .sources
get() {
  [ -d "$1" ] || git clone -q --no-checkout "https://github.com/Duto-ch/$1" "$1"
  git -C "$1" checkout -q "$2"
  echo "$1 $(git -C "$1" rev-parse --short HEAD)"
}
get RTD 8ec2d0e93cae178e648e2eb5ab23c497a8d76ae6
get enchant-tribute 663a16fb3cc2e18ebd205d67a471a0b85f143387
