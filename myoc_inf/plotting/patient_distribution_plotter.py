from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from myoc_inf.plotting.plot_saver import PlotSaver


class PatientDistributionPlotter:
    """
    A class to create a column diagram of the distribution of the patients
    among the age brackets and sexes.
    """
    def __init__(self, data: pd.DataFrame):
        """
        Constructor.
        :param pd.DataFrame data: the aggregated data
        """
        self.data = data

    def plot_patient_age_sex_distribution(self, save_dir: Path | None = None):
        """
        Plots the distribution of male and female patients across the age
        spectrum and optionally exports it to a PDF.
        :param Path | None save_dir: directory to save the PDF, if provided
        """
        fig, ax = plt.subplots(figsize=(8, 5))

        ax.set_axisbelow(True)
        ax.grid(axis='y', linestyle='--', alpha=0.7)

        sns.countplot(
            data=self.data[['Sex', 'Age Brackets']],
            x='Age Brackets',
            hue='Sex',
            palette='Set2',
            ax=ax
        )
        ax.set_title('Patient Distribution by Age Bracket and Sex')
        ax.set_xlabel('Age Bracket')
        ax.set_ylabel('Count')

        if save_dir is not None:
            PlotSaver.save_as_pdf(
                fig=fig,
                output_dir=save_dir,
                file_name='patient_distribution_by_age_and_sex'
            )
        plt.show()
