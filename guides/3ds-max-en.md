# Vargov®Design PRO for 3ds Max and Corona — user guide

Windows · 3ds Max 2020–2025 · 2026–2027 experimental · Beta 11 · 22 December 2026

[Latest guide on GitHub](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-EN.md) · [Download ZIP, 395 MB](https://vargov.ru/models/3ds-max/beta.11/Vargov-3D-Setup.zip) · [Plug-in page](https://vargov.ru/en/3ds-max) · [Video chapters](https://vargov.ru/en/video) · [3ddd Edition](https://3dsky.org/3dmodels/show/vargov-r-design-pro-dlia-3ds-max-i-corona-3ddd-edition) · [Русский](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-RU.md)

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
2. Save a copy of the scene and open Vargov 3D. Start typing a code in the Article field or click the arrow on the right to open the list. Click a result or use the up and down arrow keys and press Enter. Esc closes the list. Selecting a model reveals its settings. In Full Beta 11 you can also paste a link from Share configuration on vargov.design into this field. The plug-in processes it locally.
3. For your first pendant composition, create a horizontal Plane at ceiling height. Click Pick a point on the ceiling, then click inside the Plane. Check the lowest element in a side view.
4. Change the dimensions, click “Apply” and save the MAX scene. If you see thumbnails in place of controls, choose a preset from the gallery. Its arrangement is fixed.

<a id="install"></a>

## Install and open

1. Download the full Beta 11 ZIP from vargov.ru. You can download it without access to GitHub. Extract the installer and instructions to a folder. You can then install the plug-in and use its catalogue offline.
2. Start 3ds Max in the profile you intend to use. Drag Vargov-3D-Setup.mzp into a viewport. Leave the contents of the MZP intact.
3. The plug-in window opens after installation. To launch it again, click the three orange diamonds at the end of the main toolbar or press X and search for Vargov 3D.
4. Use RU or EN to switch languages. The window title shows the version number.

Starting with full Beta 9, the plug-in checks vargov.ru for updates in the background when you open it. If the server is unavailable, the plug-in tries GitHub. It downloads a compatible update, verifies the signature on the update metadata and checks the ZIP and MZP checksums. The update installs the next time you open the plug-in. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max. The 3ddd Edition has no automatic updates.

<a id="requirements"></a>

## Compatibility and tested versions

The Windows release targets 3ds Max 2020–2027. Support for 2026 and 2027 is experimental. Rendering requires Chaos Corona compatible with your version of Max.

We tested pasting a link, recalculating the composition and undoing changes in full Beta 8 with 3ds Max 2020.3. Try these steps in a copy of your scene before using Beta 11 on a project.

For 2021–2027 the Python and Qt interface was tested with simulated Max calls. A full session in those Max releases is still unverified. Start in an empty test scene.

The bundled catalogue works offline. Downloads, external 3ddd pages and sending enquiries require an internet connection.

<a id="editions"></a>

## Full edition and 3ddd Edition

Full Beta 11 supports 449 articles. Of these, 340 are adjustable, 44 are ready to place and 65 are available only through the gallery. The 2,512 designer compositions cover 213 articles. Some of those articles also have adjustable models. The 340 adjustable products offer 995 element size options in total.

The 3ddd Edition Beta 9 includes 449 products, 21 shapes and 2,370 designer compositions. Both editions offer the same 995 element size options across 340 adjustable products. Full Beta 11 supports configurator links and automatic updates. To update the 3ddd Edition, download the new archive from the marketplace and install it manually.

The “Article” field lists 449 products available in the plug-in. The MCP reference covers 629 catalogue codes. Check the entry for plug-in availability, placement mode and built-in designer presets.

<a id="ceiling"></a>

## Pick a ceiling, wall or floor

1. For a pendant, click inside a visible horizontal face. A Plane works from either side, even with flipped normals. You can use a 3D object snap.
2. Make sure another surface does not block the ceiling. With snaps on, check which object owns the snap marker. Automatic adjustment to a sloped ceiling is unsupported.
3. An empty scene with no geometry uses the horizontal construction grid. To verify a specific height, create a Plane at that elevation.
4. For a wall light, pick a point on a flat vertical wall at 90° to the floor. Use a level floor for a floor lamp and a level support surface for a table lamp. Sloping surfaces are unsupported.

<a id="dimensions"></a>

## Dimensions, height and ceiling offset

Choose one element size or combine sizes where available. Enter the zone length and width in plan, the cloud height and the ceiling offset. The plug-in uses millimetres.

Cloud height is the vertical distance between the highest and lowest points of the elements. Ceiling offset is the gap above the cloud. Subtract both measurements from ceiling height to find the elevation of the lowest element.

With a 3,200 mm ceiling, 400 mm offset and 900 mm cloud, the lowest element is 1,900 mm above the floor. Verify the actual clearance in the scene.

Wire lengths adapt automatically while the mounts stay on the ceiling. Type values or drag a field label horizontally. Hold Shift for 1 mm increments.

<a id="shapes"></a>

## Shape and density

Open “Composition shape” and select a shape by its icon. All 21 shapes keep their familiar order. The vector icons stay sharp as the interface scales. Adjustable compositions update in the viewport.

In panel order the shapes are cube / box, sphere, dome, cone, cylinder, pyramid, cascade, ring, wave, spiral, drop / paraboloid, lens, funnel, frame, arc / ribbon, serpentine, helix, tiers, bowl, wedge, bioform.

Start with medium density. Airy increases the space between elements and dense reduces it. Choose the custom option to enter an exact count.

For a new composition, dimensions and density determine the number of elements. In custom mode, full Beta 11 accepts 1 to 1,500 elements and 3ddd Edition Beta 9 accepts 2 to 1,500. Earlier compositions may retain their original limits. If space is tight, enlarge the zone, reduce the count or use smaller elements.

<a id="rotation"></a>

## Orientation and rotation

Open “Element placement” and choose “Vertical”, “Horizontal” or “Mix”. For rotation, select “Random”, “Radial” or “Rows”. Available options depend on the model.

Select a rotation pattern, an X, Y or Z axis and angles between −180° and 180°. The start angle must be no greater than the end angle. The arrows control direction.

With a fixed orientation, rotation is limited to a plane. If fittings intersect, restore the previous values and change one setting at a time.

<a id="g4"></a>

## Optional G4 lamps

If the product and selected sizes support G4 lamps, enable “Add G4 lamps to the composition”. For a new composition, enter 1 to 500 extra lamps in the G4 field, subject to available space. When editing an older scene, check the limit shown for that field.

Check the result in the viewport. Clear the checkbox to remove the extra lamps while keeping the main elements.

The G4 count is separate from the main element count. The panel shows 2 W per extra G4 lamp. This figure covers only the additional lamps.

<a id="authors"></a>

## Designer compositions and ready models

When a gallery is available, click “Original compositions”. In the “Composition shape” section this tile spans three standard cells. For a ready-made model, look below the photo. If you are editing, save or discard the current changes first.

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

The plug-in assigns Corona materials from the original design scenes. If a source material is unavailable, some parts use basic glass, ceramic or metal settings.

The ZIP includes a selection of material maps. Finishes, colours and reflections may differ from the original render. To inspect a material, use Pick Material from Object in the 3ds Max Material Editor and click the part. If you see Missing DLL or materials are missing, check that Corona is installed for your version of 3ds Max.

<a id="quote"></a>

## Request a quote

1. Expand “Request a quote”. Check the draft, article code and dimensions or preset number. The selected configuration and quantity matter for pricing.
2. Choose Telegram, WhatsApp, MAX or email. In MAX, paste the prepared text from the clipboard. Review the recipient and message before sending it yourself.
3. The team quotes each project individually. Production and installation require an approved technical specification. Contact info@vargov.ru for plug-in support.

<a id="troubleshooting"></a>

## Troubleshooting picking, editing and toolbar issues

If you see “Finish picking the ceiling point first”, press Esc or right-click, wait for the dialog to return and finish the current action. If this repeats in an older build, save the scene, restart Max and install full Beta 11.

If the point is unsuitable, the plug-in returns to settings with a hint. Click the pick button again. Use a horizontal ceiling for pendants, a flat vertical wall for wall lights and a level floor for floor lamps. Check object snaps and make sure nothing blocks the surface. Press Esc or right-click to cancel.

If the icon is missing, press X and search for Vargov 3D. Make sure you installed the MZP in the active Max profile. Save and restart Max if the old icon persists.

If editing is unavailable, select one part of an adjustable composition created with this version. If you changed the hierarchy, added modifiers or animated parts, use a copy saved before those changes. Check that Undo is enabled.

Try to reproduce the issue in an empty scene with a Plane. Send support the Max, Corona and plug-in versions, edition, settings, viewport, snap state and exact error. Remove personal data from screenshots.

<a id="update"></a>

## Update, uninstall and usage terms

Full Beta 9 and Beta 10 get the Beta 11 update from vargov.ru. Full Beta 8 needs access to GitHub. If the update is unavailable or you are switching from 3ddd Edition Beta 5–9, install Full Beta 11 manually. Save a copy of your scene, finish picking or editing and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can keep the previous installation in place.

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

Size in bytes — 395340966

ZIP SHA-256 `8a0a743091300f64f5d9ca208be886f623ac7a5e78a8d0210dd2b6ca15b38888`

MZP SHA-256 `7d2e431f9ca739f7a8c6cbfbb3cd46b53fe2ff673b0f76287ecce7472538a485`

### 3ddd Edition Beta 9 · 207046078 bytes

ZIP SHA-256 `3ecc59029ebdd156dfc504ce57203997014d41ad2789b8ab2f38004c92189f39`

MZP SHA-256 `1aa877f1f321bd34248341b6893ca9d2071ce392c55c0c48ec7401c5cb429342`

[info@vargov.ru](mailto:info@vargov.ru)
