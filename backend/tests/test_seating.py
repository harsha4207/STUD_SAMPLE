from app.services import seating


def test_interleave_balanced():
    dept_a = [{"student_id": "A1"}, {"student_id": "A2"}]
    dept_b = [{"student_id": "B1"}, {"student_id": "B2"}]
    result = seating.interleave_seating(dept_a, dept_b)
    assert [r["student_id"] for r in result] == ["A1", "B1", "A2", "B2"]


def test_interleave_uneven():
    dept_a = [{"student_id": "A1"}]
    dept_b = [{"student_id": "B1"}, {"student_id": "B2"}]
    result = seating.interleave_seating(dept_a, dept_b)
    assert [r["student_id"] for r in result] == ["A1", "B1", "B2"]


def test_large_data():
    dept_a = [{"student_id": f"A{i}"} for i in range(50)]
    dept_b = [{"student_id": f"B{i}"} for i in range(50)]
    result = seating.interleave_seating(dept_a, dept_b)
    assert result[0]["student_id"] == "A0"
    assert result[-1]["student_id"].startswith("B")
    assert len(result) == 100


def test_empty_lists():
    result = seating.interleave_seating([], [])
    assert result == []
