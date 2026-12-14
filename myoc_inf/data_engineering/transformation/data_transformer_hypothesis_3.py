import pandas as pd

from myoc_inf.data_downloading.data_loader import DataLoader
from myoc_inf.data_engineering.aggregation.data_aggregator_hypothesis_3 \
    import DataAggregatorHypothesis3
from myoc_inf.data_engineering.cleaning.data_cleaner_hypothesis_3 \
    import DataCleanerHypothesis3
from myoc_inf.data_engineering.cleaning.data_cleaning_helper \
    import DataCleaningHelper


class DataTransformerHypothesis3:
    """
    A class to clean and aggregate the data for analysis in hypothesis 3.
    """
    def __init__(self, data_loader: DataLoader):
        """
        Constructor.
        :param DataLoader data_loader: contains the data to prepare
        """
        self.data = data_loader.data

    def create_new_dfs(self) -> dict[str, pd.DataFrame]:
        """
        Creates the new data frames that can be used for analysis.
        :return dict[str, pd.DataFrame]: the prepared data frames
        """
        single_treatments_df = DataCleanerHypothesis3.get_single_treatment_df(
            data=self.data
        )
        aggr_treatments_df = DataAggregatorHypothesis3.aggregate_treatments(
            data=self.data
        )
        complication_df = DataCleaningHelper.get_complication_df(
            data=self.data
        )

        treatments_df = pd.concat(
            objs=[single_treatments_df, aggr_treatments_df],
            axis=1
        )
        # Order treatment rows from the largest patient count to the smallest
        ordered_cols = (
            treatments_df.astype(float)
            .sum()
            .sort_values(ascending=False)
            .index
        )
        treatments_df = treatments_df[ordered_cols]

        dfs = {
            'treatments': treatments_df,
            'complications': complication_df
        }

        return dfs
