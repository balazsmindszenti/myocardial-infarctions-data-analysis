from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from myoc_inf.plotting.plot_saver import PlotSaver


class ComplicationHeatmapPlotter:
    """
    A helper class to compute incidence and lift cross-tables and plot
    complication heatmaps across binary group indicators.
    """
    def __init__(self, group_df: pd.DataFrame, comp_df: pd.DataFrame):
        """
        Constructor.
        :param pd.DataFrame group_df: binary indicator columns for row groups
        :param pd.DataFrame comp_df: binary indicator columns for complications
        """
        self.group_df = group_df
        self.comp_df = comp_df

    def plot_complication_heatmap(
            self, group_label: str,
            mode: str = 'percentage',
            include_overall: bool = True,
            save_dir: Path | None = None,
            figsize: tuple[float, float] = (14, 8)
    ):
        """
        Plots a heatmap of complication incidence (%) or lift ratios across
        groups and optionally exports it to a PDF.
        :param str group_label: label of the group (Infarction Location or
               Treatment)
        :param str mode: 'percentage' for raw conditional rates (%) or
               'lift' for relative risk ratios vs. dataset average
        :param bool include_overall: whether to include the 'All patients' row
        :param Path | None save_dir: directory to save the PDF, if provided
        :param tuple[float, float] figsize: figure size (width, height)
        :raise ValueError: if an invalid mode or group label was given
        """
        if group_label not in {'Infarction Location', 'Treatment'}:
            raise ValueError(
                "Invalid group label! Supported: 'Infarction Location', "
                "'Treatment'."
            )

        if mode == 'percentage':
            ct_df = self.get_incidence_table(include_overall=include_overall)
            cmap = 'Reds'
            center = None
            vmin, vmax = 0.0, 50.0
            fmt = '.1f'
            cbar_label = 'Incidence (%)'
            title = f'Complication Incidence (%) by {group_label}'
        elif mode == 'lift':
            ct_df = self.get_lift_table(include_overall=include_overall)
            cmap = sns.diverging_palette(220, 15, as_cmap=True)
            center = 1.0
            vmin, vmax = 0.0, 3.0
            fmt = '.2f'
            cbar_label = 'Relative Risk (Lift vs. Dataset Average)'
            title = f'Complication Risk by {group_label} (Lift Ratio)'
        else:
            raise ValueError("Mode must be either 'percentage' or 'lift'!")

        fig, ax = plt.subplots(figsize=figsize)

        sns.heatmap(
            data=ct_df,
            annot=True,
            annot_kws={'size': 16, 'weight': 'bold'},
            fmt=fmt,
            cmap=cmap,
            center=center,
            vmin=vmin,
            vmax=vmax,
            linewidths=1.0,
            linecolor='white',
            cbar_kws={'label': cbar_label, 'pad': 0.02},
            ax=ax
        )

        # Format colorbar label and tick sizes
        cbar = ax.collections[0].colorbar
        cbar.ax.tick_params(labelsize=16)
        cbar.set_label(cbar_label, fontsize=20, fontweight='bold',
                       labelpad=10)

        ax.set_title(title, fontsize=22, fontweight='bold', pad=14)
        ax.set_xlabel('Complication / Outcome', fontsize=20,
                      fontweight='bold', labelpad=10)
        ax.set_ylabel(group_label, fontsize=20, fontweight='bold', labelpad=10)

        ax.tick_params(axis='x', labelsize=18)
        ax.tick_params(axis='y', labelsize=18)
        plt.xticks(rotation=35, ha='right', rotation_mode='anchor')
        plt.yticks(rotation=0)

        file_prefix = f"{group_label.lower().replace(' ', '_')}_"

        if save_dir is not None:
            PlotSaver.save_as_pdf(
                fig=fig,
                output_dir=save_dir,
                file_name=f'{file_prefix}complications_{mode}'
            )

        plt.show()

    def get_incidence_table(self,
                            include_overall: bool = True) -> pd.DataFrame:
        """
        Creates a cross-table of conditional incidence rates (%) showing the
        percentage of patients in each group who developed each complication.
        :param bool include_overall: whether to append an 'All patients'
               reference row at the bottom
        :return pd.DataFrame: cross-table of percentages (0 to 100)
        """
        comp_num = self.comp_df.astype(float)
        rows: dict[str, pd.Series] = {}

        for group_col in self.group_df.columns:
            mask = self.group_df[group_col] == True  # NaN -> False
            n_patients = int(mask.sum())
            row_label = f"{group_col} (n = {n_patients})"
            rows[row_label] = comp_num.loc[mask].mean(axis=0) * 100

        if include_overall:
            overall_label = f"All patients (n = {len(comp_num)})"
            rows[overall_label] = comp_num.mean(axis=0) * 100

        return pd.DataFrame(data=rows).T

    def get_lift_table(self, include_overall: bool = True) -> pd.DataFrame:
        """
        Creates a cross-table of lift ratios by dividing each group's
        complication rate by the overall dataset average (1.0 = average).
        :param bool include_overall: whether to append an 'All patients'
               reference row at the bottom
        :return pd.DataFrame: cross-table of lift ratios
        """
        pct_table = self.get_incidence_table(include_overall=include_overall)
        overall_rates = self.comp_df.astype(float).mean(axis=0) * 100
        return pct_table.div(overall_rates, axis=1)
