import pandas as pd


class DataCleanerHypothesis2:
    """
    A static class to perform data cleaning for hypothesis 2.
    """
    @staticmethod
    def get_position_df(data: pd.DataFrame) -> pd.DataFrame:
        """
        Cleans the data related to the position of the myocardial infarctions.
        :param pd.DataFrame data: the data that is to be cleaned
        :return pd.DataFrame: the data frame of the infarction positions
        """
        pos_df = pd.DataFrame(index=data.index)

        old_names = ['ant_im', 'lat_im', 'inf_im', 'post_im']
        new_names = ['Deep damage in left anterior',
                     'Deep damage in left lateral',
                     'Deep damage in left inferior',
                     'Deep damage in left posterior']

        for old, new in zip(old_names, new_names):
            pos_df[new] = pd.cut(
                data[old],
                bins=[-1, 1, 4],  # 2 categories: False (0, 1), True (2, 3, 4)
                labels=[False, True],
                right=True
            )
        pos_df['Infarction in right ventricle'] = (
            data['IM_PG_P'].replace({0: False, 1: True})
        )

        return pos_df
