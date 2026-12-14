# -*- coding: utf-8 -*-

"""
uiready.py
From the monkeypatch-22.0.466-nodeinfo package

In Houdini 22.0.466, the node info pane errors when a stream has a vector/nonscalar VDB in it,
because it tries to call round() on the tuple values which fails.

This monkey-patches over the round() function specifically for the nodeinfo module on UI startup,
adding support for tuple and list inputs so the error is fixed. It also applies an attribute to the
nodeinfo module tracking that the patch has been applied.

Updated 10/16/2026
"""

import builtins

def _monkeypatch_nodeinfo():
    try:
        from hutil.qt.info import nodeinfo
    except Exception as e:
        print(f"monkeypatch-22.0.466-nodeinfo: Could not import nodeinfo ({e})")
        return

    already_patched = getattr(nodeinfo, "_monkeypatch_nonscalar_round", False)
    if already_patched:
        return

    _builtins_round = builtins.round

    def _round(value, ndigits=None):
        if isinstance(value, (tuple, list)):
            return tuple(_builtins_round(v, ndigits) for v in value)
        if ndigits is None:
            return _builtins_round(value)
        return _builtins_round(value, ndigits)

    nodeinfo.round = _round
    nodeinfo._monkeypatch_nonscalar_round = True

if __name__ == "__main__":
    _monkeypatch_nodeinfo()
