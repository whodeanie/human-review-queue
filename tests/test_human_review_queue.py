from human_review_queue.core import ReviewItem, ReviewQueue

def test_high_risk_is_prioritized():
    queue=ReviewQueue(); queue.submit(ReviewItem("low", 2, "x", {})); queue.submit(ReviewItem("high", 9, "y", {}))
    assert queue.next().item_id == "high"

def test_resolution_records_decision():
    queue=ReviewQueue(); queue.submit(ReviewItem("x", 5, "x", {})); queue.resolve("x", "approve")
    assert queue.resolved["x"] == "approve" and queue.next() is None
