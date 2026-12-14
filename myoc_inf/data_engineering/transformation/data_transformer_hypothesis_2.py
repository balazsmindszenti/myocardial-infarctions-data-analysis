import pandas as pd

from myoc_inf.data_downloading.data_loader import DataLoader
from myoc_inf.data_engineering.aggregation.data_aggregator_hypothesis_2 \
    import DataAggregatorHypothesis2
from myoc_inf.data_engineering.cleaning.data_cleaner_hypothesis_2 \
    import DataCleanerHypothesis2
from myoc_inf.data_engineering.cleaning.data_cleaning_helper \
    import DataCleaningHelper


class DataTransformerHypothesis2:
    """
    A class to clean and aggregate the data for analysis in hypothesis 2.
    """
    def __init__(self, data_loader: DataLoader):
        """
        Constructor.
        :param DataLoader data_loader: contains the data to prepare
        """
        self.data = data_loader.data

    def create_new_dfs(self) -> dict[str, pd.DataFrame]:
        """
        Creates the new data frame that can be used for analysis.
        :return dict[str, pd.DataFrame]: the prepared data frames
        """
        position_df = DataCleanerHypothesis2.get_position_df(data=self.data)
        complication_df = DataCleaningHelper.get_complication_df(
            data=self.data
        )

        aggr_position_df = DataAggregatorHypothesis2.aggregate_positions(
            df=position_df
        )

        dfs = {
            'position': aggr_position_df,
            'complications': complication_df
        }

        return dfs
