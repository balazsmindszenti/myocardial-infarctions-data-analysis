import pandas as pd


class DataAggregationHelper:
    """
    A static class with methods of aggregation that are reusable among multiple
    hypotheses.
    """
    @staticmethod
    def bool_aggregation(data: pd.DataFrame, new_colname: str,
                         cols: list[str]) -> pd.Series:
        """
        Aggregates binary indicator columns into a single boolean Series,
        preserving rows where all specified columns are NaN as NaN.
        :param pd.DataFrame data: contains the data
        :param str new_colname: the name of the aggregated column
        :param list[str] cols: the list of column names to aggregate
        :return pd.Series: the aggregated boolean Series
        """
        col_sum = data[cols].sum(axis=1, min_count=1)
        notna_cond = col_sum.notna()

        return (col_sum
                .astype(bool)
                .where(notna_cond)
                .rename(new_colname))
