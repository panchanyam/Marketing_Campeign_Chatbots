import pandas as pd
from rasa_sdk import Action

DATA_PATH = "marketing_campaign_dataset.csv"


def load_data():
    df = pd.read_csv(DATA_PATH)

    df.fillna(0, inplace=True)

    df["ctr"] = df["clicks"] / df["impressions"]
    df["cpc"] = df["cost"] / df["clicks"].replace(0, 1)
    df["roi"] = (df["revenue"] - df["cost"]) / df["cost"].replace(0, 1)

    return df


class ActionOverview(Action):
    def name(self):
        return "action_overview"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        dispatcher.utter_message(
            text=f"""📊 Overview:
Revenue: {df['revenue'].sum():.2f}
Cost: {df['cost'].sum():.2f}
Conversions: {df['conversions'].sum()}
Avg CTR: {df['ctr'].mean():.2%}"""
        )
        return []


class ActionBestChannel(Action):
    def name(self):
        return "action_best_channel"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        best = df.groupby("channel")["revenue"].sum().idxmax()

        dispatcher.utter_message(text=f"🏆 Best Channel: {best}")
        return []


class ActionROI(Action):
    def name(self):
        return "action_roi"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        best = df.loc[df["roi"].idxmax()]

        dispatcher.utter_message(
            text=f"📈 Best ROI Campaign: {best['campaign_id']} (ROI {best['roi']:.2f})"
        )
        return []


class ActionCTR(Action):
    def name(self):
        return "action_ctr"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        dispatcher.utter_message(
            text=f"📊 Average CTR: {df['ctr'].mean():.2%}"
        )
        return []


class ActionCPC(Action):
    def name(self):
        return "action_cpc"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        dispatcher.utter_message(
            text=f"💰 Average CPC: {df['cpc'].mean():.2f}"
        )
        return []


class ActionTopCampaign(Action):
    def name(self):
        return "action_top_campaign"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        top = df.groupby("campaign_id")["revenue"].sum().idxmax()

        dispatcher.utter_message(text=f"🚀 Top Campaign: {top}")
        return []


class ActionRegionPerformance(Action):
    def name(self):
        return "action_region_performance"

    def run(self, dispatcher, tracker, domain):
        df = load_data()

        region = df.groupby("region")["revenue"].sum().idxmax()

        dispatcher.utter_message(text=f"🌍 Best Region: {region}")
        return []