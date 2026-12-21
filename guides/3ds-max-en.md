# Vargov®Design PRO for 3ds Max and Corona — user guide

Windows · 3ds Max 2020–2025 · 2026–2027 experimental · Beta 9 · 22 December 2026

[Latest guide on GitHub](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-EN.md) · [Download ZIP, 389 MB](https://vargov.ru/models/3ds-max/beta.9/Vargov-3D-Setup.zip) · [Plug-in page](https://vargov.ru/en/3ds-max) · [Video chapters](https://vargov.ru/en/video) · [3ddd Edition](https://3dsky.org/3dmodels/show/vargov-r-design-pro-dlia-3ds-max-i-corona-3ddd-edition) · [Русский](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-RU.md)

## Contents

1. [Your first composition](#start)
2. [Install and open](#install)
3. [Compatibility and tested versions](#requirements)
4. [Full edition and 3ddd Edition](#editions)
5. [Pick a ceiling, wall or floor](#ceiling)
6. [Dimensions, height and ceiling offset](#dimensions)
7. [Shape and density](#shapes)
8. [Orientation and rotation](#rotation)
9. [Optional G4 lamps](#g4)
10. [Designer compositions and ready models](#authors)
11. [Move, save and edit again](#edit)
12. [Materials and rendering in Corona](#corona)
13. [Request a quote](#quote)
14. [Troubleshooting picking, editing and toolbar issues](#troubleshooting)
15. [Update, uninstall and usage terms](#update)
16. [Get help in Claude and ChatGPT](#mcp)

<a id="start"></a>

## Your first composition

1. The free Vargov®Design PRO plug-in runs inside 3ds Max for Windows. It builds geometry, suspension wires and mounts with Corona materials in your scene. You can work directly in Max without the web configurator or an FBX import.
2. Save a copy of your scene. For a quick test, create a horizontal Plane at ceiling height and open Vargov 3D. In full Beta 9, enter the complete product code including any suffix in the product code field, or paste a link copied with “Share configuration” in the configurator. Settings and placement buttons become available once a valid model is selected. The plug-in processes the link locally.
3. For an adjustable model, keep the initial settings. Click “Pick a point on the ceiling” and click inside the plane. Check the lowest element in a side view.
4. Change the dimensions, click “Apply” and save the MAX scene. If you see thumbnails in place of controls, choose a preset from the gallery. Its arrangement is fixed.

<a id="install"></a>

## Install and open

1. Download the full Beta 9 ZIP from vargov.ru. You can download it without access to GitHub. Extract the installer and instructions to a folder. You can then install the plug-in and use its catalogue offline.
2. Start 3ds Max in the profile you intend to use. Drag Vargov-3D-Setup.mzp into a viewport. Leave the contents of the MZP intact.
3. The plug-in window opens after installation. To launch it again, click the three orange diamonds at the end of the main toolbar or press X and search for Vargov 3D.
4. Use RU or EN to switch languages. The window title shows the version number.

Starting with full Beta 9, the plug-in checks vargov.ru for updates in the background when you open it. If the server is unavailable, the plug-in tries GitHub. It downloads a compatible update, verifies the signature on the update metadata and checks the ZIP and MZP checksums. The update installs the next time you open the plug-in. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max. The 3ddd Edition has no automatic updates.

<a id="requirements"></a>

## Compatibility and tested versions

The Windows release targets 3ds Max 2020–2027. Support for 2026 and 2027 is experimental. Rendering requires Chaos Corona compatible with your version of Max.

We tested pasting a link, recalculating the composition and undoing changes in full Beta 8 with 3ds Max 2020.3. Try these steps in a copy of your scene before using Beta 9 on a project.

For 2021–2027 the Python and Qt interface was tested with simulated Max calls. A full session in those Max releases is still unverified. Start in an empty test scene.

The bundled catalogue works offline. Downloads, external 3ddd pages and sending enquiries require an internet connection.

<a id="editions"></a>

## Full edition and 3ddd Edition

Full Beta 9 supports 449 articles. Of these, 340 are adjustable, 44 are ready to place and 65 are available only through the gallery. The 2,512 designer compositions cover 213 articles. Some of those articles also have adjustable models. The 340 adjustable products offer 995 element size options in total.

The 3ddd Edition Beta 6 includes 449 products, 21 shapes and 2,370 designer compositions. It has fewer element sizes and an automatic limit of 144 elements. Install full Beta 9 to paste configurator links, access the full size range and receive automatic updates.

Search recognises 629 catalogue codes. A search match alone does not guarantee insertion. Check the placement mode and built-in presets for your code. These counts apply to the bundled release.

<a id="ceiling"></a>

## Pick a ceiling, wall or floor

1. For a pendant, click inside a visible horizontal face. A Plane works from either side, even with flipped normals. You can use a 3D object snap.
2. Make sure another surface does not block the ceiling. With snaps on, check which object owns the snap marker. Automatic adjustment to a sloped ceiling is unsupported.
3. An empty scene with no geometry uses the horizontal construction grid. To verify a specific height, create a Plane at that elevation.
4. Follow the button label on a ready model. Pick a vertical wall face for a sconce and a level support surface for a floor or table lamp.

<a id="dimensions"></a>

## Dimensions, height and ceiling offset

Choose one element size or combine sizes where available. Enter the zone length and width in plan, the cloud height and the ceiling offset. The plug-in uses millimetres.

Cloud height is the vertical distance between the highest and lowest points of the elements. Ceiling offset is the gap above the cloud. Subtract both measurements from ceiling height to find the elevation of the lowest element.

With a 3,200 mm ceiling, 400 mm offset and 900 mm cloud, the lowest element is 1,900 mm above the floor. Verify the actual clearance in the scene.

Wire lengths adapt automatically while the mounts stay on the ceiling. Type values or drag a field label horizontally. Hold Shift for 1 mm increments.

<a id="shapes"></a>

## Shape and density

Open the shape section and select a layout. An adjustable composition updates in the viewport.

In panel order the shapes are cube / box, sphere, dome, cone, cylinder, pyramid, cascade, ring, wave, spiral, drop / paraboloid, lens, funnel, frame, arc / ribbon, serpentine, helix, tiers, bowl, wedge, bioform.

Start with medium density. Airy increases the space between elements and dense reduces it. Choose the custom option to enter an exact count.

Full Beta 9 calculates the number of elements from the dimensions and density, up to a technical limit of 1,500. For a manual count, enter 2 to 144 elements. If space is tight, enlarge the zone, reduce the count or select smaller elements.

<a id="rotation"></a>

## Orientation and rotation

Open Element placement. Keep the original orientation or choose vertical, horizontal or mixed where supported.

Select a rotation pattern, an X, Y or Z axis and angles between −180° and 180°. The start angle must be no greater than the end angle. The arrows control direction.

Fixed-orientation models may allow only rotation in plan. If mounts overlap, restore the original orientation and change one setting at a time.

<a id="g4"></a>

## Optional G4 lamps

If the model and selected sizes support G4, enable “Add G4 lamps to the composition”. Set 1 to 144 extra lamps, subject to the available space.

Check the result in the viewport. Clear the checkbox to remove the extra lamps while keeping the main elements.

The G4 count is separate from the main element count. The panel shows 2 W per extra G4 lamp. This figure covers only the additional lamps.

<a id="authors"></a>

## Designer compositions and ready models

Click “Author compositions”. For adjustable models the button comes before the shape tiles. For ready models it appears below the image. Apply or discard any edits in progress first.

In the embedded gallery, select a thumbnail and check the variant number. Click the placement button and pick the indicated surface. “Back to settings” keeps the placed composition in the scene.

Designer presets preserve the original dimensions and arrangement. To change dimensions, use the adjustable mode if available for your model. A ready model may offer placement only.

In the full edition, “3ddd ↗” opens an external selection when there are no built-in presets. For 226 codes this is an article search, and for 10 it opens the ribbon series. Downloads there follow the platform’s terms.

<a id="edit"></a>

## Move, save and edit again

1. Move the composition as a unit along the ceiling plane. Check the mounts and lowest point in a side view after changing the height or offset.
2. For an adjustable composition, click “Apply”, then save the MAX scene. After reopening, select one component or its root and click “Edit selected”.
3. “Cancel” or closing the window before applying removes a new preview. When editing an existing composition, cancellation restores its previous settings. Max also tracks individual changes in Undo and Redo.
4. Reselect after Ctrl+Z. Changing the set of parts can rebuild geometry. Finish the layout before making manual edits to parts or materials. Keep a copy of the original scene.

<a id="corona"></a>

## Materials and rendering in Corona

Check that Corona is installed for your Max release. In Render Setup choose Corona, set the camera, light the interior and adjust exposure. Start with a small test render.

Corona materials for all 449 articles come from designer scenes. Some assignments follow geometry and finish. Additional parts may use standard Vargov®Design hardware materials.

External textures and the studio environment are omitted from the ZIP. Surface patterns, colours and reflections can differ from catalogue images. For a Missing DLL message or absent materials, first check Corona compatibility with this Max release.

<a id="quote"></a>

## Request a quote

1. Expand “Request a quote”. Check the draft, article code and dimensions or preset number. The selected configuration and quantity matter for pricing.
2. Choose Telegram, WhatsApp, MAX or email. In MAX, paste the prepared text from the clipboard. Review the recipient and message before sending it yourself.
3. The team quotes each project individually. Production and installation require an approved technical specification. Contact info@vargov.ru for plug-in support.

<a id="troubleshooting"></a>

## Troubleshooting picking, editing and toolbar issues

If you see “Finish picking the ceiling point first”, press Esc or right-click, wait for the dialog to return and finish the current action. If this repeats in an older build, save the scene, restart Max and install full Beta 9.

In Beta 9, clicking the toolbar icon while picking keeps the current operation active. After a miss the dialog gives a hint. Start picking again near the centre of a horizontal face. Check snapping, obstructions and ceiling visibility.

If the icon is missing, press X and search for Vargov 3D. Make sure you installed the MZP in the active Max profile. Save and restart Max if the old icon persists.

If editing is unavailable, select one part of an adjustable composition created with this version. If you changed the hierarchy, added modifiers or animated parts, use a copy saved before those changes. Check that Undo is enabled.

Try to reproduce the issue in an empty scene with a Plane. Send support the Max, Corona and plug-in versions, edition, settings, viewport, snap state and exact error. Remove personal data from screenshots.

<a id="update"></a>

## Update, uninstall and usage terms

Full Beta 8 can update to Beta 9 automatically through GitHub. If you cannot access GitHub, use an earlier version or are switching from the 3ddd Edition, install full Beta 9 manually once. Save a copy of your scene, finish picking or editing and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can leave the previous version in place.

Starting with full Beta 9, the plug-in checks vargov.ru for updates in the background when you open it. If the server is unavailable, the plug-in tries GitHub. It downloads a compatible update, verifies the signature on the update metadata and checks the ZIP and MZP checksums. The update installs the next time you open the plug-in. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max. The 3ddd Edition has no automatic updates.

To remove the plug-in, open it, press F11, run Vargov3D_Uninstall() in MAXScript Listener and confirm. Restart Max. Placed objects remain in saved scenes.

The plug-in is free for personal and commercial visualization. Resale and separate redistribution of models are prohibited. Use the ZIP linked in this guide.

<a id="mcp"></a>

## Get help in Claude and ChatGPT

With Vargov®Design connected, ask for the full 3ds Max plug-in guide or a specific step. To look up a model, give its exact article code, edition and optional preset number.

Try “How do I install the MZP?”, “Why can’t I pick the ceiling in 3ds Max?”, “Does my model support extra G4 lamps in the plug-in?” or “How do I edit the composition after reopening a MAX file?”.

The remote server is https://vargov.ru/api/mcp. Use ask_brand for help. In a local build from Vargov MCP source, use max_plugin_guide. The chat can guide you through Max. It does not install the plug-in or edit your scene.

For a separate FBX or IFC4 model, request a configurator export with dimensions. The MZP is an installer for the plug-in.

## Verify the download

Size in bytes — 388774651

SHA-256 `97e00a795740efbe99f203d15539d643502982dc8003a34fa8b632b2cc0cdbbf`

[info@vargov.ru](mailto:info@vargov.ru)
