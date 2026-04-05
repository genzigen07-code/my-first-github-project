from datetime import datetime

now = datetime.now()

print("=" * 30)
print("  현재 날짜 및 시간 출력기")
print("=" * 30)
print(f"  날짜: {now.strftime('%Y년 %m월 %d일')}")
print(f"  시간: {now.strftime('%H시 %M분 %S초')}")
print("=" * 30)
