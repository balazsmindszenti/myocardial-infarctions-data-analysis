import numpy as np
import pandas as pd

from myoc_inf.data_engineering.aggregation.data_aggregation_helper import \
    DataAggregationHelper


class DataAggregatorHypothesis1:
    """
    A static class with methods to aggregate the data for analysis in
    hypothesis 1.
    """
    @staticmethod
    def get_bool_aggregated_cols(data: pd.DataFrame) -> list[pd.Series]:
        """
        A method to conduct the aggregation of the boolean columns.
        :param pd.DataFrame data: contains the data
        :return list[pd.Series]: the aggregated columns
        """
        # Column name lists
        s_anam_rhythm_list = [
            'nr_' + i for i in ['01', '02', '03', '04', '07', '08', '11']
        ]
        s_anam_block_list = [
            'np_' + i for i in ['01', '04', '05', '07', '08', '09', '10']
        ]
        s_anam_endocr_list = [
            'endocr_' + i for i in ['01', '02', '03']
        ]
        s_anam_pulmon_list = [
            'zab_leg_' + i for i in ['01', '02', '03', '06']
        ]
        s_hosp_rhythm_list = [
            'n_r_ecg_p_' + i for i in ['01', '02', '03', '04', '05', '06',
                                       '08', '09', '10']
        ]
        s_hosp_block_list = [
            'n_p_ecg_p_' + i for i in ['01', '03', '04', '05', '06', '07',
                                       '08', '09', '10', '11', '12']
        ]
        s_fibr_list = [
            'fibr_ter_' + i for i in ['01', '02', '03', '05', '06', '07',
                                      '08']
        ]

        # Preparing variables for calling the data aggregator
        new_names = ['Rhythm problems in the anamnesis',
                     'Electrical signal block in the anamnesis',
                     'Endocrinological disorder in the anamnesis',
                     'Pulmonary disorder in the anamnesis',
                     'Rhythm problems at hospital',
                     'Electrical signal block at hospital',
                     'Fibrinolytic therapy']
        old_names = [s_anam_rhythm_list, s_anam_block_list,
                     s_anam_endocr_list, s_anam_pulmon_list,
                     s_hosp_rhythm_list, s_hosp_block_list,
                     s_fibr_list]

        # Aggregation
        new_cols = [
            DataAggregationHelper.bool_aggregation(
                data=data,
                new_colname=new_name,
                cols=old_names
            )
            for new_name, old_names in zip(new_names, old_names)
        ]

        return new_cols

    @staticmethod
    def bp_aggregation(data: pd.DataFrame) -> pd.DataFrame:
        """
        Creates a data frame with new columns that are derived from the
        original database, aggregating the columns related to blood pressure.
        These columns are converted from continuous data to categorical data.
        :param pd.DataFrame data: contains the data
        :return pd.DataFrame: the data frame with the aggregated columns
        """
        bp_df = pd.DataFrame(index=data.index)

        for syst_colname, diast_colname, colname in zip(
                ['S_AD_KBRIG', 'S_AD_ORIT'],
                ['D_AD_KBRIG', 'D_AD_ORIT'],
                ['Blood pressure (emergency cardiology team)',
                 'Blood pressure (intensive care unit)']
        ):
            syst = data[syst_colname]
            diast = data[diast_colname]

            # Most likely an invalid result (but syst: 20, diast: 0 goes into
            # low)
            invalid_cond = ((syst >= 90) & (diast == 0)) | (syst < diast)

            not_nan_cond = syst.notna() & diast.notna() & ~invalid_cond

            # Zero: sytolic = 0 and diastolic = 0
            zero_cond = (syst == 0) & (diast == 0)

            # Low: systolic < 90 and diastolic < 60
            low_cond = (syst < 90) & (diast < 60) & ~zero_cond

            # Healthy: systolic 90-119 and diastolic 60-79
            healthy_cond = ((syst >= 90) & (syst < 120)
                            & (diast >= 60) & (diast < 80))

            # Elevated: systolic 120-129 and diastolic 60-79
            elevated_cond = ((syst >= 120) & (syst < 130)
                             & (diast >= 60) & (diast < 80))

            # Severe hypertension: systolic > 180 or diastolic > 120
            severe_cond = (syst > 180) | (diast > 120)

            # Stage 2 hypertension: systolic >= 140 or diastolic >= 90
            # (below severe)
            stage2_cond = ((syst >= 140) | (diast >= 90)) & ~severe_cond

            # Stage 1 hypertension: systolic 130-139 or diastolic 80-89
            # (below stage 2)
            stage1_cond = ((((syst >= 130) & (syst < 140))
                            | ((diast >= 80) & (diast < 90)))
                           & ~stage2_cond
                           & ~severe_cond)

            # Mixed: remaining valid pairs
            # (e.g., low systolic with normal/elevated diastolic)
            mixed_cond = (not_nan_cond
                          & ~zero_cond
                          & ~low_cond
                          & ~healthy_cond
                          & ~elevated_cond
                          & ~stage1_cond
                          & ~stage2_cond
                          & ~severe_cond)

            bp_col = pd.Series(data=np.nan, index=data.index,
                               dtype=object)

            bp_col[zero_cond] = 'Zero'
            bp_col[low_cond] = 'Low'
            bp_col[healthy_cond] = 'Healthy'
            bp_col[elevated_cond] = 'Elevated'
            bp_col[stage1_cond] = 'Stage 1 Hypertension'
            bp_col[stage2_cond] = 'Stage 2 Hypertension'
            bp_col[severe_cond] = 'Severe Hypertension'
            bp_col[mixed_cond] = 'Mixed'

            bp_df[colname] = bp_col.where(cond=not_nan_cond)

        return bp_df

    @staticmethod
    def ecg_aggregation(data: pd.DataFrame) -> pd.DataFrame:
        """
        Aggregates the six columns related to ECG rhythm into one column based
        on whether the electrical impulses started in the SA (sinoatrial node)
        or somewhere else, and what their frequency was.
        :param pd.DataFrame data: contains the data
        :return pd.DataFrame: the data frame with the aggregated columns
        """
        ecg_df = pd.DataFrame(index=data.index)

        sinus_normal = data['ritm_ecg_p_01'].replace(
            to_replace={1: 'sinus 60-90', 0: np.nan}
        )
        sinus_high = data['ritm_ecg_p_07'].replace(
            to_replace={1: 'sinus >90', 0: np.nan}
        )
        sinus_low = data['ritm_ecg_p_08'].replace(
            to_replace={1: 'sinus <60', 0: np.nan}
        )
        cols = ['ritm_ecg_p_' + i for i in ['02', '04', '06']]
        not_sinus_sum = data[cols].sum(axis=1, min_count=1)

        not_sinus = (
            pd.Series(data='not sinus', index=data.index, dtype=object)
            .where(not_sinus_sum > 0)
        )

        ecg_df['ECG Rhythm'] = (sinus_normal
                                .fillna(value=sinus_high)
                                .fillna(value=sinus_low)
                                .fillna(value=not_sinus))

        return ecg_df
