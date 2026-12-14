import pandas as pd


class DataCleanerHypothesis3:
    """
    A static class to perform data cleaning for hypothesis 3.
    """
    @staticmethod
    def get_single_treatment_df(data: pd.DataFrame) -> pd.DataFrame:
        """
        Cleans the single-column ICU treatment indicators into boolean columns.
        :param pd.DataFrame data: contains the data to be cleaned
        :return pd.DataFrame: the data frame of single-column ICU treatments
        """
        treat_df = pd.DataFrame(index=data.index)

        old_names = ['ASP_S_n', 'GEPAR_S_n', 'ANT_CA_S_n', 'TRENT_S_n',
                     'B_BLOK_S_n', 'NITR_S', 'TIKL_S_n']
        new_names = ['Aspirin (ICU)', 'Heparin (ICU)',
                     'Calcium channel blockers (ICU)',
                     'Trental (ICU)', 'Beta-blockers (ICU)',
                     'Liquid nitrates (ICU)', 'Ticlid (ICU)']

        for old, new in zip(old_names, new_names):
            treat_df[new] = data[old].replace({0: False, 1: True})

        return treat_df
