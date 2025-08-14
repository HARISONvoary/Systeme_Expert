from flask import render_template, request
from .expert_system import MediExpert, Symptomes
from .pharma_expert import pharma_expert

def init_routes(app):

    @app.route('/', methods=['GET'])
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

        if engine.result:
            return render_template("result.html", maladie=engine.result, traitement=engine.treatment)
        else:
            return render_template("result.html", maladie="Aucun diagnostic trouvé", traitement="Consultez un professionnel.")
    
    @app.route('/pharma', methods=['GET', 'POST'])
    def pharma():
        if request.method == 'POST':
            maladie = request.form.get('maladie', '')
            infos = {
                "age": request.form.get("age", "0"),
                "grossesse": request.form.get("grossesse", "n"),
                "allergie_paracetamol": request.form.get("allergie_paracetamol", "n"),
                "allergie_ibuprofene": request.form.get("allergie_ibuprofene", "n"),
                "allergie_penicilline": request.form.get("allergie_penicilline", "n"),
                "insuffisance_renale": request.form.get("insuffisance_renale", "n"),
                "ulcere": request.form.get("ulcere", "n"),
                "maladie_hepatique": request.form.get("maladie_hepatique", "n"),
                "hypertension": request.form.get("hypertension", "n"),
                "asthme": request.form.get("asthme", "n"),
                "toux_grasse": request.form.get("toux_grasse", "n"),
            }
            result = pharma_expert(maladie, infos)
            return render_template("pharma_result.html", maladie=maladie, result=result)
        return render_template("pharma_form.html")