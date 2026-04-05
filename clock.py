import time
from datetime import datetime

print("🕐 실시간 시계 시작 (종료하려면 Ctrl+C)")
print()

try:
    while True:
        now = datetime.now()
        time_str = now.strftime("%Y년 %m월 %d일  %H:%M:%S")
        print(f"\r  ⏰  {time_str}", end="", flush=True)
        time.sleep(1)

except KeyboardInterrupt:
    print("\n\n⏹️  시계를 종료했습니다.")
