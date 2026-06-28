import pygetwindow as gw


class RuntimeState:

    def get_open_windows(self):

        windows = []

        for window in gw.getAllWindows():

            title = window.title.strip()

            if title:
                windows.append(title)

        return windows

    def build_message(self):

        windows = self.get_open_windows()
        print(windows)

        if windows:
            window_text = "\n".join(
                f"- {w}"
                for w in windows
            )
        else:
            window_text = "- None"

        return {
            "role": "system",
            "content": f"""
Current Computer

Open Windows

{window_text}
"""
        }