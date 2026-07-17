class RiskService:

    @staticmethod
    def calculate_risk(hb: float, bp: str):

        try:
            systolic = int(bp.split("/")[0])
        except:
            systolic = 0

        if hb < 11 or systolic >= 140:
            return "High Risk"

        return "Normal"