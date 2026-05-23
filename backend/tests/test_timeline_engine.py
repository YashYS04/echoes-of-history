from simulation.timeline_engine import TimelineEngine


def test_warn_caesar_creates_branch():
    engine = TimelineEngine()
    branch = engine.maybe_branch("I warn Caesar about betrayal", {"unrest": 0.4})

    assert branch is not None
    assert branch.parent_id == "canonical"
    assert branch.canonical is False
    assert engine.checkpoints


def test_branch_compare_separates_canonical_and_simulated():
    engine = TimelineEngine()
    branch = engine.maybe_branch("Prevent the assassination", {"unrest": 0.4})
    result = engine.compare("canonical", branch.id)

    assert result["left"]["canonical"] is True
    assert result["right"]["canonical"] is False
    assert result["differences"]
