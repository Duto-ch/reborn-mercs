"""python3 shoot.py [now a b c] → <용병>_<이름>.webp. WHO=arthur|thorsten, STILL=1 이면 사진만"""
import os; os.environ.setdefault('WHO','arthur'); os.environ.setdefault('TAG','s')
exec(open(os.path.dirname(os.path.abspath(__file__))+'/../필살기/shoot.py').read().replace("range(13,53,2 if k=='c' else 1)","range(5,45,2)"))
