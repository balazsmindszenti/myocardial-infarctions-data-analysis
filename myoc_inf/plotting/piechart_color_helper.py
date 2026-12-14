import matplotlib.colors as mcolors
import seaborn as sns


class PiechartColorHelper:
    """
    A static class that provides methods for assisting with the plotting of
    piecharts, specifically with getting the proper colors for the chart.
    """
    @staticmethod
    def get_color_map(col: str, categories: list) -> dict:
        """
        Creates the colors for a given column and its ordered categories.
        :param str col: the given column
        :param list categories: the categories
        """
        if col in ['Blood pressure (emergency cardiology team)',
                   'Blood pressure (intensive care unit)']:
            color_map = {
                'Zero': '#000000',                  # Black
                'Low': '#4575b4',                   # Cool blue
                'Healthy': '#e0e0e0',               # Light gray
                'Elevated': '#fcbba1',              # Soft light red
                'Stage 1 Hypertension': '#fb6a4a',  # Medium red
                'Stage 2 Hypertension': '#cb181d',  # Strong red
                'Severe Hypertension': '#67000d',   # Dark red
                'Mixed': '#85a166',                 # Muted sage green
            }
        elif col == 'ECG Rhythm':
            color_map = {
                'sinus <60': '#4575b4',    # Cool blue (bradycardia)
                'sinus 60-90': '#e0e0e0',  # Light gray (normal sinus)
                'sinus >90': '#cb181d',    # Strong red (tachycardia)
                'not sinus': '#85a166',    # Muted sage green
            }
        elif col == 'Time to hospital':
            color_map = {
                '< 2h': '#fff5f0',    # < 2 hours
                '2-4h': '#fee0d2',    # 2-4 hours
                '4-6h': '#fcbba1',    # 4-6 hours
                '6-8h': '#fc9272',    # 6-8 hours
                '8-12h': '#fb6a4a',   # 8-12 hours
                '12-24h': '#ef3b2c',  # 12-24 hours
                '> 1d': '#cb181d',    # > 1 day
                '> 2d': '#a50f15',    # > 2 days
                '> 3d': '#67000d',    # > 3 days
            }
        elif col == 'Fibrinolytic therapy':
            color_map = {
                True: '#8da0cb',  # Muted blue
                False: '#e0e0e0'  # Light gray
            }
        elif set(categories) <= {True, False}:
            color_map = {
                True: '#fc8d62',   # Orange (condition present)
                False: '#66c2a5',  # Green (condition absent)
            }
        else:
            palette = sns.color_palette(
                'Set2', n_colors=max(len(categories), 2)
            )
            color_map = dict(zip(categories, palette))

        return color_map

    @staticmethod
    def is_dark_color(color: str | tuple[float, ...]) -> bool:
        """
        Returns True if a color has low perceived luminance and requires
        white text.
        :param str color: the color to check luminance on
        :return bool: the verdict on whether it is dark or light
        """
        r, g, b = mcolors.to_rgb(color)
        luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
        return luminance < 0.42
