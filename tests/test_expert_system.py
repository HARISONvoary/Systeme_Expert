from flask import Flask
from app.expert_system import MediExpert, Symptomes

def test_expert_system():
    # Create an instance of the expert system
    engine = MediExpert()

    # Test case 1: Symptoms indicating flu
    engine.reset()
    engine.declare(Symptomes(fievre=True, toux=True, fatigue=True))
    engine.run()
    assert engine.facts.get('diagnostic') == "Grippe"

    # Test case 2: Symptoms indicating COVID-19
    engine.reset()
    engine.declare(Symptomes(fievre=True, toux=True, perte_odorat=True))
    engine.run()
    assert engine.facts.get('diagnostic') == "COVID-19"

    # Test case 3: Symptoms indicating malaria
    engine.reset()
    engine.declare(Symptomes(fievre=True, frissons=True, transpiration=True))
    engine.run()
    assert engine.facts.get('diagnostic') == "Paludisme"

    # Test case 4: Symptoms indicating cold
    engine.reset()
    engine.declare(Symptomes(nez_bouche=True, eternuements=True, toux_seche=True))
    engine.run()
    assert engine.facts.get('diagnostic') == "Rhume"