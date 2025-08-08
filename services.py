#!/usr/bin/env python3
import iterm2
import asyncio
import json

async def main(connection):
    app = await iterm2.async_get_app(connection)

    window = app.current_terminal_window

    if window is not None:
        sessions = window.current_tab.sessions
        if len(sessions) > 5:
            for session in sessions:
                # Send Ctrl-C (SIGINT) to stop the running process
                await session.async_send_text("\x03")
                for _ in range(50):
                    # contents = await session.async_get_screen_contents()
                    # session.async_send_text("echo HELLO")
                    # if ("something" in contents.line(0).string):
                        # await session.async_close()
                    # await asyncio.sleep(0.1)
        else:
            with open('file.txt', 'r') as file:
                data = json.load(file)
                data

            pane1 = window.current_tab.current_session
            await pane1.async_send_text("tail -f log/development.log\n")
            await asyncio.sleep(0.5)
            await pane1.async_set_name("Development Log")

            pane2 = await pane1.async_split_pane(vertical=True)
            await pane2.async_send_text("yarn build --watch\n")
            await asyncio.sleep(0.5)
            await pane2.async_set_name("Javascript Build")

            pane3 = await pane1.async_split_pane(vertical=False)
            await pane3.async_send_text("bundle exec sidekiq -q medium -q default --config config/sidekiq.yml\n")
            await asyncio.sleep(0.5)
            await pane3.async_set_name("Sidekiq")

            pane4 = await pane2.async_split_pane(vertical=False)
            await pane4.async_send_text("yarn build:css --watch\n")
            await asyncio.sleep(0.5)
            await pane4.async_set_name("CSS Build")
    else:
        print("No current window found.")

iterm2.run_until_complete(main)
