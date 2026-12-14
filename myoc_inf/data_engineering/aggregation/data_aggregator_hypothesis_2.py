import pandas as pd


class DataAggregatorHypothesis2:
    """
    A static class to aggregate data for hypothesis 2.
    """
    @staticmethod
    def aggregate_positions(df: pd.DataFrame):
        """
        Aggregates the position categories into the analyzed categories of
        deep damage to the walls:
        Only left inferior, Only left anterior, Only left lateral,
        Only left posterior, Multiple walls, Right ventricular.
        """
        lv_cols = ['Deep damage in left inferior',
                   'Deep damage in left anterior',
                   'Deep damage in left lateral',
                   'Deep damage in left posterior']
        rv_col = 'Infarction in right ventricle'

        lv_num = df[lv_cols].astype(float)
        rv_num = df[rv_col].astype(float)
        lv_sum = lv_num.sum(axis=1, min_count=1)
        all_notna = df[lv_cols + [rv_col]].notna().all(axis=1)

        aggr_df = pd.DataFrame(index=df.index)

        single_wall_map = {
            'Only left inferior': 'Deep damage in left inferior',
            'Only left anterior': 'Deep damage in left anterior',
            'Only left lateral': 'Deep damage in left lateral',
            'Only left posterior': 'Deep damage in left posterior'
        }

        for new_col, source_col in single_wall_map.items():
            cond = (
                (lv_num[source_col] == 1)
                & (lv_sum == 1)
                & (rv_num == 0)
            )
            aggr_df[new_col] = cond.where(all_notna)

        aggr_df['Multiple walls'] = (
            ((lv_sum >= 2) & (rv_num == 0))
            .where(lv_sum.notna())
        )
        aggr_df['Right ventricular'] = (
            (rv_num == 1)
            .where(rv_num.notna())
        )
        aggr_df['No deep damage'] = (
            (lv_sum == 0) & (rv_num == 0)
        ).where(all_notna)

        return aggr_df
