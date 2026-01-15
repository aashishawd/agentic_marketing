#!/usr/bin/env python
import warnings

# Suppress specific warnings to ensure clean output
warnings.filterwarnings("ignore", category=UserWarning, message=".*pkg_resources is deprecated.*")
warnings.filterwarnings("ignore", category=UserWarning, message=".*Mixing V1 models and V2 models.*")

from agentic_marketing.crew import InstagramCrew
import datetime
import os


def run():
    # Replace with your inputs, it will automatically interpolate any tasks and agents information
    
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY not found in environment variables. Please set it in .env file.")
        return

    inputs = {
        'current_date': datetime.datetime.now().strftime("%Y-%m-%d"),
        'instagram_description': 'A premium automotive lifestyle page featuring reviews, news, and stunning car photography.',
        'topic_of_the_week': 'Latest Luxury Car Trends and Electric Vehicles',
    }
    InstagramCrew().crew().kickoff(inputs=inputs)