import pandas as pd


class DataCleaningHelper:
    """
    A static class that contains helper methods for data cleaning.
    """
    @staticmethod
    def get_complication_df(data: pd.DataFrame) -> pd.DataFrame:
        """
        Cleans the data related to the complications and lethal outcome.
        :param pd.DataFrame data: the data to be cleaned
        :return pd.DataFrame: the data frame of the complications
        """
        comp_df = pd.DataFrame(index=data.index)
        old_names = ['FIBR_PREDS', 'PREDS_TAH', 'JELUD_TAH', 'FIBR_JELUD',
                     'A_V_BLOK', 'OTEK_LANC', 'RAZRIV', 'DRESSLER', 'ZSN',
                     'REC_IM', 'P_IM_STEN']
        new_names = ['Atrial fibrillation', 'Supraventricular tachycardia',
                     'Ventricular tachycardia', 'Ventricular fibrillation',
                     'Third-degree AV block', 'Pulmonary edema',
                     'Myocardial rupture', 'Dressler syndrome',
                     'Chronic heart failure', 'Infarction relapse',
                     'Post-infarction angina']

        for old, new in zip(old_names, new_names):
            comp_df[new] = data[old].replace({0: False, 1: True})

        # Lethal outcome: False (0: alive), True (1-7: dead)
        comp_df['Lethal outcome'] = pd.cut(
            data['LET_IS'],
            bins=[-1, 0, 7],
            labels=[False, True],
            right=True
        )

        return comp_df
