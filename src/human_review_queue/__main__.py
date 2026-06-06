from .core import ReviewItem, ReviewQueue
def main():
    q=ReviewQueue(); q.submit(ReviewItem("case-1", 9, "low confidence", {})); print(q.next())
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
