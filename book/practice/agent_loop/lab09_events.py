"""JunyoungJung · 2026-12-16 · 배송 알림의 시각과 수신자 추적"""
from heapq import heappop, heappush


class Inbox:
    def __init__(self):
        self.events = []
        self.closed = set()

    def schedule(self, due, owner, job):
        heappush(self.events, (due, owner, job))

    def poll(self, now):
        while self.events and self.events[0][0] <= now:
            due, owner, job = heappop(self.events)
            if (owner, job) not in self.closed:
                self.closed.add((owner, job))
                yield due, owner, job


if __name__ == "__main__":
    inbox = Inbox()
    inbox.schedule(5, "상담A", "배송완료")
    inbox.schedule(6, "상담A", "배송완료")
    inbox.schedule(5, "상담B", "배송완료")
    inbox.schedule(12, "상담A", "다시확인")
    print("만기 | 꺼낸 시각 | 상담 | 작업")
    for now in [4, 7, 13]:
        for due, owner, job in inbox.poll(now):
            print(f"{due}초 | {now}초 | {owner} | {job}")
