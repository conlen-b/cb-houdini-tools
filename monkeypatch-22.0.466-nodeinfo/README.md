# **[Houdini 22.0.466 Node Info Pane Bug Fix Package](./sop_cb_align_with_oriented_bounding_box.1.0.hdalc)**
<img src="./docs/monkey-patch-bug.jpg" alt="Thumbnail" />

A Houdini package to "monkey patch" in a fix for the H22.0.466 bug where previewing the node info pane in a stream with a non-scalar VDB causes the pane to freeze and/or not update.

In Houdini 22.0.466, the node info pane errors when a stream has a vector/nonscalar VDB in it, because it tries to call ``round()`` on the tuple which fails.

This package monkey-patches over the ``round()`` Python function only for the nodeinfo module on UI startup, adding support for tuple and list inputs so the error is fixed. It also applies an attribute to the nodeinfo module tracking that the patch has been applied. It runs on UI load with a uiready.py file.

## Installation
1. Download the folder `monkeypatch-22.0.466-nodeinfo`.
2. Move the files to Houdini's `packages` folder (eg. on Windows ``C:\Users\<USERNAME>\Documents\houdini22.0\packages``):
   - Copy the `monkeypatch-22.0.466-nodeinfo` folder into Houdini's `packages` directory
   - Inside the `monkeypatch-22.0.466-nodeinfo` folder, copy the `monkeypatch-22.0.466-nodeinfo.json` file and place it directly into Houdini's `packages` directory

    **Example Folder Structure:**  
    ```text
    ├── houdini22.0
        ├── packages/
            ├── monkeypatch-22.0.466-nodeinfo.json
            └── /monkeypatch-22.0.466-nodeinfo
                └── (package files incl. python3.13libs folder)
    ```
3. The package will be automatically loaded/enabled in Houdini 22.0.466, applying the monkey patch and fixing the bug.
    - I have only experienced this bug in 22.0.466, but it might be present in neighboring versions. If so, edit ``packages/monkeypatch-22.0.466-nodeinfo.json`` and set the ``houdini_version == '22.0.466'`` to whichever version you want to apply the fix in.
    - If you want to disable it, edit ``packages/monkeypatch-22.0.466-nodeinfo.json`` and set one of the ``'true'`` in the line ``"enable" : "'true' == 'true' and houdini_version == '22.0.466'"`` to ``'false'``.
        - Since part of the loading requirement is the ``houdini_version``, this is how I made it toggleable in the .json.