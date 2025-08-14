from app import create_app
from flask import render_template, request, jsonify
from app.expert_system import MediExpert, Symptomes

app = create_app()

@app.route('/')
def index():
     return render_template('index.html')

@app.route('/diagnostic', methods=['POST'])
def diagnostic():
    symptomes = {
        'fievre': 'fievre' in request.form,
        'toux': 'toux' in request.form,
        'fatigue': 'fatigue' in request.form,
        'perte_odorat': 'perte_odorat' in request.form,
        'frissons': 'frissons' in request.form,
        'transpiration': 'transpiration' in request.form,
        'nez_bouche': 'nez_bouche' in request.form,
        'eternuements': 'eternuements' in request.form,
        'toux_seche': 'toux_seche' in request.form
    }

    engine = MediExpert()
    engine.reset()
    engine.declare(Symptomes(**symptomes))
    engine.run()

    if engine:
        return render_template("result.html", maladie=engine)
    else:
        return render_template("result.html", maladie="Aucun diagnostic trouvé", traitement="Consultez un professionnel.")


if __name__ == "__main__":
    app.run(debug=True)