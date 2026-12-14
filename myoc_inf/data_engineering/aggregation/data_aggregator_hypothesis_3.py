import pandas as pd

from myoc_inf.data_engineering.aggregation.data_aggregation_helper \
    import DataAggregationHelper


class DataAggregatorHypothesis3:
    """
    A static class with methods to aggregate treatment columns for analysis
    in hypothesis 3.
    """
    @staticmethod
    def aggregate_treatments(data: pd.DataFrame) -> pd.DataFrame | pd.Series:
        """
        Aggregates multi-stage and multi-day treatment columns (Emergency
        Cardiology Team + ICU days 1-3, and fibrinolytic therapy variants)
        into binary 'received at any point' columns.
        :param pd.DataFrame data: contains the raw data
        :return pd.DataFrame: data frame with aggregated treatment columns
        """
        treatment_groups = {
            'Opioids (any)': ['NA_KB', 'NA_R_1_n', 'NA_R_2_n', 'NA_R_3_n'],
            'NSAIDs (any)': ['NOT_NA_KB', 'NOT_NA_1_n', 'NOT_NA_2_n',
                             'NOT_NA_3_n'],
            'Lidocaine (any)': ['LID_KB', 'LID_S_n'],
            'Fibrinolytic therapy': [
                'fibr_ter_' + i for i in ['01', '02', '03', '05', '06',
                                          '07', '08']
            ]
        }

        aggr_series = [
            DataAggregationHelper.bool_aggregation(
                data=data, new_colname=new_name, cols=cols
            )
            for new_name, cols in treatment_groups.items()
        ]

        return pd.concat(objs=aggr_series, axis=1)
