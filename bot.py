import time

def calculate_wpm(start_time, end_time, typed_text):
    time_taken = end_time - start_time  # seconds
    words = len(typed_text.split())
    wpm = (words / time_taken) * 60
    return wpm

def calculate_accuracy(reference_text, typed_text):
    correct_chars = 0
    total_chars = len(reference_text)
    
    for i in range(min(len(typed_text), total_chars)):
        if typed_text[i] == reference_text[i]:
            correct_chars += 1

    accuracy = (correct_chars / total_chars) * 100
    return accuracy

def typing_test():
    paragraph = "The quick brown fox jumps over the lazy dog."

    print("Type the following paragraph as fast and accurately as you can:\n")
    print(paragraph)
    print("\nWhen you’re ready, press Enter and start typing...")

    input()  # wait for user to be ready

    start_time = time.time()
    typed_text = input()
    end_time = time.time()

    wpm = calculate_wpm(start_time, end_time, typed_text)
    accuracy = calculate_accuracy(paragraph, typed_text)

    print(f"\nYour WPM: {wpm:.2f}")
    print(f"Your Accuracy: {accuracy:.2f}%")

    if accuracy < 90:
        print("Try to focus more on accuracy!")
    elif wpm < 30:
        print("Try to increase your speed!")
    else:
        print("Great job! Keep practicing!")

if __name__ == "__main__":
    typing_test()
