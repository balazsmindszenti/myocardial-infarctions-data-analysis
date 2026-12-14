import pandas as pd

from myoc_inf.data_downloading.data_loader import DataLoader
from myoc_inf.data_engineering.aggregation.data_aggregator_hypothesis_1 \
    import DataAggregatorHypothesis1
from myoc_inf.data_engineering.cleaning.data_cleaner_hypothesis_1 \
    import DataCleanerHypothesis1


class DataTransformerHypothesis1:
    """
    A class to aggregate and clean the data for analysis in hypothesis 1.
    """
    def __init__(self, data_loader: DataLoader):
        """
        Constructor.
        :param DataLoader data_loader: contains the data to prepare
        """
        self.data = data_loader.data

    def create_new_df(self) -> pd.DataFrame | pd.Series:
        """
        Creates the new data frame that can be used for analysis.
        :return pd.DataFrame: the aggregated and cleaned data frame
        """
        non_aggr_cols = DataCleanerHypothesis1.clean_non_aggregated_cols(
            data=self.data
        )
        bool_aggr_cols = DataAggregatorHypothesis1.get_bool_aggregated_cols(
            data=self.data
        )
        df_bp = DataAggregatorHypothesis1.bp_aggregation(data=self.data)
        df_ecg = DataAggregatorHypothesis1.ecg_aggregation(data=self.data)

        new_data = (bool_aggr_cols + non_aggr_cols + [df_bp, df_ecg])

        new_df = pd.concat(
            objs=new_data,
            axis=1
        )

        brackets = [0, 50, 65, 75, 150]
        labels = ['Under 50', '50-64', '65-74', '75 and over']

        new_df['Age Brackets'] = pd.cut(
            new_df['Age'], bins=brackets, labels=labels, right=False
        )

        return new_df
