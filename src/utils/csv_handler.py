import pandas as pd
import os

class CSVHandler:
    def __init__(self, file_path: str, columns: list):
        """
        Initialize the CSV handler.

        :param file_path: Path to the CSV file
        :param columns: List of column names for the CSV
        """
        self.file_path = file_path
        self.columns = columns

        # Ensure folder exists
        folder = os.path.dirname(self.file_path)
        if folder and not os.path.exists(folder):
            os.makedirs(folder, exist_ok=True)

        # If file doesn't exist or is empty, create it with headers
        if not os.path.exists(self.file_path) or os.path.getsize(self.file_path) == 0:
            pd.DataFrame(columns=self.columns).to_csv(self.file_path, index=False)

    def read(self) -> pd.DataFrame:
        """
        Read the CSV into a pandas DataFrame.
        If the file is empty, return an empty DataFrame with correct columns.
        """
        try:
            df = pd.read_csv(self.file_path)
            if df.empty:
                return pd.DataFrame(columns=self.columns)
            return df
        except pd.errors.EmptyDataError:
            # File exists but empty
            return pd.DataFrame(columns=self.columns)
        except Exception as e:
            raise RuntimeError(f"Error reading CSV file {self.file_path}: {e}")

    def write(self, df: pd.DataFrame):
        """
        Write the DataFrame to CSV safely.

        :param df: pandas DataFrame to write
        """
        try:
            df.to_csv(self.file_path, index=False)
        except Exception as e:
            raise RuntimeError(f"Error writing CSV file {self.file_path}: {e}")
