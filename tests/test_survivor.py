import pytest
from main.survivor import Survivor

def test_survivor_has_name():
    survivor = Survivor('Mary')
    assert survivor.name == 'Mary'

def test_survivor_has_0_wounds():
    survivor = Survivor('Mary')
    assert survivor.wounds == 0

def test_survivor_with_2_wounds_dies():
    survivor = Survivor('Mary')
    survivor.gets_attacked(2)
    assert survivor.wounds == 2
    assert not survivor.is_alive

def test_survivor_with_additional_wounds_ignored():
    survivor = Survivor('Mary')
    survivor.gets_attacked(3)
    assert survivor.wounds == 2
    assert not survivor.is_alive

def test_survivor_with_1_wound_is_alive():
    survivor = Survivor('Mary')
    survivor.gets_attacked(1)
    assert survivor.wounds == 1
    assert survivor.is_alive

def test_negative_attacks_throw_exception():
    survivor = Survivor('Mary')
    with pytest.raises(RuntimeError) as e:
        survivor.gets_attacked(-1)
    assert str(e.value) == 'Attacks cannot be negative.'

def test_survivor_starts_with_3_actions():
    survivor = Survivor('Mary')
    assert survivor.actions == 3
    

# ToDo: Each Survivor starts with the ability to perform 3 Actions per turn.
@pytest.mark.skip
def test_survivor_carries_max_5_equipment():
    equipment = ["Baseball bat", "Frying pan", "Katana", "Pistol", "Bottled Water", "Molotov"]
    survivor = Survivor('Mary')
    for item in equipment:
        survivor.add_equipment(item)
    assert len(list(survivor.equipment)) == 5

@pytest.mark.skip
def test_max_2_equipment_in_hand():
    equipment = ["Baseball bat", "Frying pan", "Katana"]
    survivor = Survivor('Mary')
    for item in equipment:
        survivor.add_equipment(item)
    assert len(survivor.equipment_in_hand) == 2 


# Up to 2 pieces of carried Equipment are "In Hand"; the rest are "In Reserve".
# Examples of Equipment: "Baseball bat", "Frying pan", "Katana", "Pistol", "Bottled Water", "Molotov"