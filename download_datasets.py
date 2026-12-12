import io
import os
import time
import urllib.error
import urllib.request

import pandas

DOWNLOAD_TIMEOUT_SECONDS = 30
DOWNLOAD_MAX_ATTEMPTS = 3


def download_csv(url):
    """Download a CSV from `url` as a DataFrame.

    Transient network errors (timeouts, connection failures, 5xx
    responses) are retried with backoff, so a single dropped
    connection to an elimu.ai analytics server does not fail the
    whole run. 4xx responses are not retried, as they will not
    succeed on a subsequent attempt.
    """
    last_error = None
    for attempt in range(1, DOWNLOAD_MAX_ATTEMPTS + 1):
        try:
            with urllib.request.urlopen(
                url, timeout=DOWNLOAD_TIMEOUT_SECONDS
            ) as response:
                content = response.read()
            return pandas.read_csv(io.BytesIO(content))
        except urllib.error.HTTPError as error:
            if 400 <= error.code < 500:
                raise
            last_error = error
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            last_error = error

        if attempt < DOWNLOAD_MAX_ATTEMPTS:
            delay = 2 ** attempt
            print(
                f'Download failed (attempt {attempt}/{DOWNLOAD_MAX_ATTEMPTS}): '
                f'{last_error}; retrying in {delay}s...'
            )
            time.sleep(delay)

    raise last_error


def main():
    # Supported languages: https://github.com/elimu-ai/model/blob/main/src/main/java/ai/elimu/model/v2/enums/Language.java
    languages = [
        'ENG',
        'HIN',
        'TGL',
        'THA',
        'VIE'
    ]
    print(f'languages: {languages}')

    # Download datasets for each language
    for language in languages:
        print()
        print(f'language: {language}')

        os.makedirs(f'lang-{language}', exist_ok=True)

        students_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/students.csv'
        print(f'students_csv_url: {students_csv_url}')
        students_dataframe = download_csv(students_csv_url)
        print(f'students_dataframe: \n{students_dataframe}')
        students_file_path = f'lang-{language}/students.csv'
        print(f'students_file_path: {students_file_path}')
        students_dataframe.to_csv(students_file_path, index=False)

        for _, student in students_dataframe.iterrows():
            print()
            print(f'student.id: {student.id}')

            os.makedirs(f'lang-{language}/student-id-{student.id}', exist_ok=True)

            letter_sound_learning_events_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/{student.id}/letter-sound-learning-events.csv'
            print(f'letter_sound_learning_events_csv_url: {letter_sound_learning_events_csv_url}')
            letter_sound_learning_events_dataframe = download_csv(letter_sound_learning_events_csv_url)
            print(f'letter_sound_learning_events_dataframe: \n{letter_sound_learning_events_dataframe}')
            letter_sound_learning_events_file_path = f'lang-{language}/student-id-{student.id}/letter_sound-learning-events.csv'
            print(f'letter_sound_learning_events_file_path: {letter_sound_learning_events_file_path}')
            letter_sound_learning_events_dataframe.to_csv(letter_sound_learning_events_file_path, index=False)

            word_learning_events_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/{student.id}/word-learning-events.csv'
            print(f'word_learning_events_csv_url: {word_learning_events_csv_url}')
            word_learning_events_dataframe = download_csv(word_learning_events_csv_url)
            print(f'word_learning_events_dataframe: \n{word_learning_events_dataframe}')
            word_learning_events_file_path = f'lang-{language}/student-id-{student.id}/word-learning-events.csv'
            print(f'word_learning_events_file_path: {word_learning_events_file_path}')
            word_learning_events_dataframe.to_csv(word_learning_events_file_path, index=False)

            number_learning_events_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/{student.id}/number-learning-events.csv'
            print(f'number_learning_events_csv_url: {number_learning_events_csv_url}')
            number_learning_events_dataframe = download_csv(number_learning_events_csv_url)
            print(f'number_learning_events_dataframe: \n{number_learning_events_dataframe}')
            number_learning_events_file_path = f'lang-{language}/student-id-{student.id}/number-learning-events.csv'
            print(f'number_learning_events_file_path: {number_learning_events_file_path}')
            number_learning_events_dataframe.to_csv(number_learning_events_file_path, index=False)

            storybook_learning_events_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/{student.id}/storybook-learning-events.csv'
            print(f'storybook_learning_events_csv_url: {storybook_learning_events_csv_url}')
            storybook_learning_events_dataframe = download_csv(storybook_learning_events_csv_url)
            print(f'storybook_learning_events_dataframe: \n{storybook_learning_events_dataframe}')
            storybook_learning_events_file_path = f'lang-{language}/student-id-{student.id}/storybook-learning-events.csv'
            print(f'storybook_learning_events_file_path: {storybook_learning_events_file_path}')
            storybook_learning_events_dataframe.to_csv(storybook_learning_events_file_path, index=False)

            video_learning_events_csv_url = f'http://{language.lower()}.elimu.ai/analytics/students/{student.id}/video-learning-events.csv'
            print(f'video_learning_events_csv_url: {video_learning_events_csv_url}')
            video_learning_events_dataframe = download_csv(video_learning_events_csv_url)
            print(f'video_learning_events_dataframe: \n{video_learning_events_dataframe}')
            video_learning_events_file_path = f'lang-{language}/student-id-{student.id}/video-learning-events.csv'
            print(f'video_learning_events_file_path: {video_learning_events_file_path}')
            video_learning_events_dataframe.to_csv(video_learning_events_file_path, index=False)


if __name__ == '__main__':
    main()
