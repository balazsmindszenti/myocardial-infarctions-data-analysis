from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from myoc_inf.plotting.piechart_color_helper import PiechartColorHelper
from myoc_inf.plotting.plot_saver import PlotSaver


class PiechartPlotter:
    """
    A class that is responsible for the creation of pie chart plots.
    """
    def __init__(self, data: pd.DataFrame):
        """
        Constructor.
        :param pd.DataFrame data: the data to plot
        """
        self.data = data

    def plot_pie_by_group(self, col: str, group_col: str,
                          save_dir: Path | None = None,
                          min_pct_label: float = 3.5,
                          pctdistance: float = 0.72,
                          figsize: tuple[float, float] | None = None,
                          legend_cols: int | None = None):
        """
        Helper method to create a clean row of grouped pie charts with a
        single shared legend and optional PDF export.
        :param str col: the name of the column that contains the data
        :param str group_col: the column to group subplots by ('Sex',
               'Age Brackets')
        :param Path | None save_dir: directory to save the row PDF, if provided
        :param float min_pct_label: minimum slice percentage to display text
        :param float pctdistance: radial position of percentage text (0 to 1)
        :param tuple[float, float] | None figsize: size (width, height)
        :param int | None legend_cols: number of columns in the shared legend
        """
        ct_df = pd.crosstab(
            index=self.data[col],
            columns=self.data[group_col]
        )

        custom_category_order: dict[str, list[str]] = {
            'Blood pressure (emergency cardiology team)': [
                'Zero', 'Low', 'Healthy', 'Elevated', 'Stage 1 Hypertension',
                'Stage 2 Hypertension', 'Severe Hypertension', 'Mixed'
            ],
            'Blood pressure (intensive care unit)': [
                'Zero', 'Low', 'Healthy', 'Elevated', 'Stage 1 Hypertension',
                'Stage 2 Hypertension', 'Severe Hypertension', 'Mixed'
            ],
            'ECG Rhythm': [
                'sinus <60', 'sinus 60-90', 'sinus >90', 'not sinus'
            ],
            'Time to hospital': [
                '< 2h', '2-4h', '4-6h', '6-8h', '8-12h', '12-24h',
                '> 1d', '> 2d', '> 3d']
        }

        # Ensuring correct order
        if col in custom_category_order:
            ordered_idx = [category
                           for category in custom_category_order[col]
                           if category in ct_df.index]
            ct_df = ct_df.reindex(index=ordered_idx)
        elif set(ct_df.index) <= {True, False}:
            ordered_idx = [category
                           for category in [True, False]
                           if category in ct_df.index]
            ct_df = ct_df.reindex(index=ordered_idx)

        # Initializing figures
        n_plots = ct_df.columns.size
        if n_plots == 4:
            nrows, ncols = 2, 2
            default_figsize = (9.2, 8.6)
        else:
            nrows, ncols = 1, n_plots
            default_figsize = (4.6 * n_plots, 5.0)

        if figsize is None:
            figsize = default_figsize

        fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=figsize)
        axes_list = [axes] if n_plots == 1 else list(axes.flat)

        # Getting colors
        color_map = PiechartColorHelper.get_color_map(
            col=col, categories=ct_df.index.to_list()
        )
        colors = [color_map[category] for category in ct_df.index]

        for ax, group_name in zip(axes_list, ct_df.columns):
            counts = ct_df[group_name]
            total = counts.sum()

            _, _, autotexts = ax.pie(
                counts,
                labels=None,
                colors=colors,
                autopct=(lambda pct: f'{pct:.1f}%'
                         if pct >= min_pct_label else ''),
                pctdistance=pctdistance,
                startangle=90,
                counterclock=False,
                wedgeprops={'edgecolor': 'white', 'linewidth': 1.5}
            )

            for color, autotext in zip(colors, autotexts):
                autotext.set_fontsize(9.5)
                autotext.set_fontweight('bold')
                autotext.set_color(
                    '#ffffff'
                    if PiechartColorHelper.is_dark_color(color)
                    else '#1f1f1f'
                )

            ax.set_title(
                f"{group_name} (n = {total})",
                fontsize=13.5,
                pad=10
            )
            ax.set_aspect('equal')

        # Single shared legend below the row of pie charts
        handles = [
            plt.Rectangle(xy=(0, 0), width=1, height=1,
                          color=color_map[category])
            for category in ct_df.index
        ]
        if legend_cols is None:
            legend_cols = min(3, len(ct_df.index))

        fig.suptitle(col, fontsize=16, fontweight='bold', y=0.97)
        fig.legend(
            handles=handles,
            labels=ct_df.index.to_list(),
            title=col,
            loc='upper center',
            bbox_to_anchor=(0.5, 0.06),
            ncol=legend_cols,
            frameon=False,
            fontsize=11.5,
            title_fontsize=12
        )
        fig.subplots_adjust(
            wspace=0.12,
            hspace=0.26,
            bottom=0.16,
            top=0.84
        )

        if save_dir is not None:
            PlotSaver.save_as_pdf(
                fig=fig,
                output_dir=save_dir,
                file_name=f"{col}__by_{group_col}"
            )

        plt.show()
