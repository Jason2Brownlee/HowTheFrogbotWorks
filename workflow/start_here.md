# Continue How the Frogbot Works

The project is already initialized. The optional [project instructions](project_instructions.txt) point each chat to [the generated context](context.md). Use the latest ZIP and [current prompt](next.md). See [setup](setup.md) for local installation.

## Continue in fresh chats

Use these commands for the first follow-up and after each completed task.

```sh
make zip
make next
make prompt | pbcopy
```

Read the attachment bullets, then paste the copied block in a fresh chat with **build/project.zip**. The first project includes the layouts. Regular reviews omit them. The public entry page and release review tasks include them automatically. For a separate question about the site, run `make zip-full` and attach **build/project_full.zip**.

Save the returned update as **~/Downloads/update.zip**. From the project directory run the following commands.

```sh
make inspect
make apply
```

Apply the small manuscript edits shown in the response and read the result. Bulk changes and project records are already installed. Make a new snapshot for the next chat. You can also open **workflow/next.md** on GitHub to copy the prompt. Use **workflow/ad_hoc.md** to investigate an idea between scheduled tasks.

Install the workflow update even when the manuscript is unchanged. Always attach the current project snapshot for the next task. Keep update ZIPs separate.
