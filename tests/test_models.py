"""Tests for the models module."""

from gavel.models import BatchEvaluationResult, EvaluationResult, Status


class TestStatus:
    """Tests for Status enum."""

    def test_status_values(self):
        """Test that status enum has correct values."""
        assert Status.APPROVE.value == "approve"
        assert Status.REJECT.value == "reject"
        assert Status.REVIEW.value == "review"


class TestEvaluationResult:
    """Tests for EvaluationResult dataclass."""

    def test_evaluation_result_creation(self):
        """Test creating an evaluation result."""
        result = EvaluationResult(
            value="test",
            status=Status.APPROVE,
            confidence=1.0,
            comment="Test comment",
            rule_name="TestRule",
            metadata={"key": "value"},
        )

        assert result.value == "test"
        assert result.status == Status.APPROVE
        assert result.confidence == 1.0
        assert result.comment == "Test comment"
        assert result.rule_name == "TestRule"
        assert result.metadata == {"key": "value"}

    def test_evaluation_result_without_metadata(self):
        """Test creating evaluation result without metadata."""
        result = EvaluationResult(
            value="test",
            status=Status.APPROVE,
            confidence=1.0,
            comment="Test comment",
            rule_name="TestRule",
        )

        assert result.metadata is None


class TestBatchEvaluationResult:
    """Tests for BatchEvaluationResult dataclass."""

    def test_batch_evaluation_result_creation(self):
        """Test creating a batch evaluation result."""
        results = [
            EvaluationResult(
                value="apple",
                status=Status.APPROVE,
                confidence=1.0,
                comment="Approved",
                rule_name="TestRule",
            ),
            EvaluationResult(
                value="banana",
                status=Status.REJECT,
                confidence=1.0,
                comment="Rejected",
                rule_name="TestRule",
            ),
        ]

        batch = BatchEvaluationResult(results=results, column_name="fruits")

        assert len(batch.results) == 2
        assert batch.column_name == "fruits"

    def test_to_dataframe(self):
        """Test converting batch results to DataFrame."""
        results = [
            EvaluationResult(
                value="apple",
                status=Status.APPROVE,
                confidence=1.0,
                comment="Approved",
                rule_name="TestRule",
            ),
            EvaluationResult(
                value="poison",
                status=Status.REJECT,
                confidence=1.0,
                comment="Rejected",
                rule_name="TestRule",
            ),
        ]

        batch = BatchEvaluationResult(results=results)
        df = batch.to_dataframe()

        assert len(df) == 2
        assert "value" in df.columns
        assert "status" in df.columns
        assert "confidence" in df.columns
        assert "comment" in df.columns
        assert "rule_name" in df.columns

        assert df.iloc[0]["value"] == "apple"
        assert df.iloc[0]["status"] == "approve"
        assert df.iloc[1]["value"] == "poison"
        assert df.iloc[1]["status"] == "reject"

    def test_summary(self):
        """Test getting summary of batch results."""
        results = [
            EvaluationResult(
                value="apple",
                status=Status.APPROVE,
                confidence=1.0,
                comment="Approved",
                rule_name="TestRule",
            ),
            EvaluationResult(
                value="banana",
                status=Status.APPROVE,
                confidence=1.0,
                comment="Approved",
                rule_name="TestRule",
            ),
            EvaluationResult(
                value="poison",
                status=Status.REJECT,
                confidence=1.0,
                comment="Rejected",
                rule_name="TestRule",
            ),
            EvaluationResult(
                value="unknown",
                status=Status.REVIEW,
                confidence=0.5,
                comment="Needs review",
                rule_name="TestRule",
            ),
        ]

        batch = BatchEvaluationResult(results=results)
        summary = batch.summary()

        assert summary["approve"] == 2
        assert summary["reject"] == 1
        assert summary["review"] == 1
