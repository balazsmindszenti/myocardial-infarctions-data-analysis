import pandas as pd


class DataCleanerHypothesis1:
    """
    A static class with static method to perform data cleaning in hypothesis 1.
    """
    @staticmethod
    def clean_non_aggregated_cols(data: pd.DataFrame) -> list[pd.DataFrame]:
        """
        A method to clean up the columns that aren't aggregated but used in
        data analysis.
        :param pd.DataFrame data: the data to be cleaned
        :return list[pd.DataFrame]: the cleaned up columns
        """
        # Age and sex
        df_age = (data['AGE']
                  .rename('Age').to_frame())
        df_sex = (data['SEX']
                  .replace(to_replace={0: 'female', 1: 'male'})
                  .rename('Sex').to_frame())

        # Presence of hypokalemia
        hypo_notna = data['GIPO_K'].notna()
        df_hypo = (data['GIPO_K']
                   .to_frame().rename(columns={'GIPO_K': 'Hypokalemia'})
                   .astype(bool)
                   .where(hypo_notna))

        # Time to hospital after CHD attack
        replace_dict = {
            1.0: '< 2h', 2.0: '2-4h', 3.0: '4-6h',
            4.0: '6-8h', 5.0: '8-12h', 6.0: '12-24h',
            7.0: '> 1d', 8.0: '> 2d', 9.0: '> 3d'
        }
        df_hosp_time = (data['TIME_B_S']
                        .to_frame()
                        .replace(to_replace=replace_dict)
                        .rename(columns={'TIME_B_S': 'Time to hospital'}))

        non_aggr_cols = [df_age, df_sex, df_hypo, df_hosp_time]

        return non_aggr_cols
