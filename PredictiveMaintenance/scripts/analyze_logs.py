"""Example of how to analyze maintenance logs using OpenAI (or Azure OpenAI).
This script prints simple summaries. Replace OPENAI_API_KEY with your key or
use Azure OpenAI endpoint + azure.identity for production.
"""
import pandas as pd
import os
# If using openai library:
# import openai
# openai.api_key = os.environ.get('OPENAI_API_KEY')

DATA_IN = os.path.join(os.path.dirname(__file__), '..', 'data', 'logs.csv')

def summarize_logs():
    df = pd.read_csv(DATA_IN, parse_dates=['timestamp'])
    summary = df.groupby(['machine_id','action']).size().unstack(fill_value=0)
    print('Action counts by machine:')
    print(summary)
    # For an LLM-based summary: send df text to OpenAI or Azure OpenAI and request recommendations.

if __name__ == '__main__':
    summarize_logs()
