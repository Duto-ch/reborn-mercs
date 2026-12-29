"""폴더 위치. 재료 저장소 둘은 tools/sources.sh 가 .sources/ 에 받아 둔다."""
import pathlib
G = pathlib.Path(__file__).resolve().parent.parent
S = G / '.sources'
RTD, ET = S / 'RTD', S / 'enchant-tribute'
BUILD = G / 'build'
BUILD.mkdir(exist_ok=True)
