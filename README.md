# cb-houdini-tools
A collection of various tools and hip files created for SideFX Houdini.

Please feel free to tip if any of these tools help your workflow and you'd like to support me!  
https://www.paypal.me/conlenb

## [Hip Quips!](/hip-quips/)
Standalone hip files (not packaged tools) showing various techniques.

| [Hip Quips Folder](/hip-quips/) |
| --- |

## Tools
- **[POP Interaction Forces HDA:](/pop-interaction-forces/)** A Houdini Digital Asset (HDA) for the DOP level implementing DreamWorks Animation's paper "Shaping Particle Simulations with Interaction Forces" (Can Yuksel et al.). This tool enables complex and art-directable particle motion and shaping derived from the existing intrinsic qualities of the particle field.
- **[Optimal Transport SOP HDA:](/sinkhorn-based-log-domain-optimal-transport/)** A Houdini Digital Asset (HDA) for the SOP level that provides a convenient wrapper over my Optimal Transport Python scripts.
- **[Align With Oriented Bounding Box SOP HDA:](/align-with-oriented-bounding-box/)** A Houdini Digital Asset (HDA) for the SOP level that aligns objects square to the world axes using the oriented bounding box.
- **[Copy Parms To Other Node:](/copy-parms-to-other-node/)** A Python script to copy a parm or all parms in source parm folder from source node to the destination node.
- **[Texture Frequency Equalizer COP HDA:](/texture-frequency-equalizer-cop/)** A Houdini Digital Asset (HDA) for the COP level that allows you to art-direct the 
"lens texture" and modulation transfer function (MTF) of your images.

## Misc.
- **[Houdini 22.0.466 Node Info Pane Bug Fix Package:](/monkeypatch-22.0.466-nodeinfo/)** A Houdini package to "monkey patch" a fix for the 22.0.466 bug where previewing the node info pane in a stream with a non-scalar VDB causes it to freeze and/or not update.