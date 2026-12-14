from pathlib import Path

import pandas as pd

from myoc_inf.data_downloading.data_loader import DataLoader
from myoc_inf.plotting.piechart_plotter import PiechartPlotter


class SubgroupPiePlotter:
    """
    A static class for creating piecharts of subgroups of aggregated
    categories.
    """
    @staticmethod
    def plot_endocrinology_subgroups_by_sex(data_loader: DataLoader,
                                            save_dir: Path | None = None):
        """
        Creates three pie charts comparing male and female patients for the
        three endocrinological disorder subgroups in the anamnesis (diabetes
        mellitus, obesity, and thyrotoxicosis) and optionally saves them as
        PDFs.
        :param DataLoader data_loader: contains the raw data to prepare and
               plot
        :param Path | None save_dir: directory to save the PDFs, if provided
        """
        raw_data = data_loader.data
        endocr_df = pd.DataFrame(index=raw_data.index)

        endocr_df['Sex'] = raw_data['SEX'].replace(
            to_replace={0: 'female', 1: 'male'}
        )

        old_names = ['endocr_01', 'endocr_02', 'endocr_03']
        new_names = ['Diabetes mellitus in the anamnesis',
                     'Obesity in the anamnesis',
                     'Thyrotoxicosis in the anamnesis']

        for old, new in zip(old_names, new_names):
            notna_cond = raw_data[old].notna()
            endocr_df[new] = (raw_data[old]
                              .astype(bool)
                              .where(notna_cond))

        endocr_pie_plotter = PiechartPlotter(data=endocr_df)

        for col in new_names:
            endocr_pie_plotter.plot_pie_by_group(
                col=col,
                group_col='Sex',
                save_dir=save_dir
            )
