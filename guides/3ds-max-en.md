# Vargov®Design PRO for 3ds Max and Corona — user guide

Windows · 3ds Max 2020–2025 · 2026–2027 experimental · Beta 12 · 22 December 2026

[Latest guide on GitHub](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-EN.md) · [Download ZIP, 419 MB](https://vargov.ru/models/3ds-max/beta.12/Vargov-3D-Setup.zip) · [Plug-in page](https://vargov.ru/en/3ds-max) · [Video chapters](https://vargov.ru/en/video) · [3ddd Edition](https://3dsky.org/3dmodels/show/vargov-r-design-pro-dlia-3ds-max-i-corona-3ddd-edition) · [Русский](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-RU.md)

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
16. [What’s new in Beta 12 and where to find Tools PRO](#tools)
17. [Place a pendant above a table or kitchen island](#placement)
18. [Transfer a layout between the configurator and 3ds Max](#links)
19. [Viewport visibility and the central cube](#viewport)
20. [Save a project specification as a PDF](#pdf)
21. [Get help in Claude and ChatGPT](#mcp)

<a id="start"></a>

## Your first composition

1. The free Vargov®Design PRO plug-in runs inside 3ds Max for Windows. It builds geometry, suspension wires and mounts with Corona materials in your scene. You can work directly in Max without the web configurator or an FBX import.
2. Save a copy of the scene and open Vargov 3D. Enter a product code in the Article field or open Tools PRO and choose a model in the photo catalogue. To place a new composition from a link, paste the link from “Share configuration” into the Article field. The plug-in reads it locally.
3. For your first pendant composition, create a horizontal Plane at ceiling height. Click Pick a point on the ceiling, then click inside the Plane. Check the lowest element in a side view.
4. Change the dimensions, click “Apply” and save the MAX scene. If you see thumbnails in place of controls, choose a preset from the gallery. Its arrangement is fixed.

<a id="install"></a>

## Install and open

1. Download the ZIP from vargov.ru for all 2,512 designer presets immediately. You can download it without GitHub access. The 3ddd starter includes 1,200 presets. Extract the archive to a folder. Both packages support offline installation and use.
2. Start 3ds Max in the profile you intend to use. Drag Vargov-3D-Setup.mzp into a viewport. Leave the contents of the MZP intact.
3. The plug-in window opens after installation. To launch it again, click the three orange diamonds at the end of the main toolbar or press X and search for Vargov 3D.
4. Use RU or EN to switch languages. The window title shows the version number.

<a id="requirements"></a>

## Compatibility and tested versions

The Windows release targets 3ds Max 2020–2027. Support for 2026 and 2027 is experimental. Rendering requires Chaos Corona compatible with your version of Max.

We tested the new tools in 3ds Max 2020 on sample scenes. Before starting a project, make a copy of your file and test placement, editing and cancellation.

For 2021–2027 the Python and Qt interface was tested with simulated Max calls. A full session in those Max releases is still unverified. Start in an empty test scene.

The full catalogue, photo search, layouts and materials work locally. You need internet access to download updates, open websites and send a quote request.

<a id="editions"></a>

## Full edition and 3ddd Edition

Full Beta 12 supports 449 articles. Of these, 340 are adjustable, 44 are ready to place and 65 are available only through the gallery. The 2,512 designer compositions cover 214 articles. Some of those articles also have adjustable models. The 340 adjustable products offer 995 element size options in total.

The Full Beta 11 starter on 3ddd and 3dsky includes all 449 products, 21 shapes and 1,200 original layouts for 213 products. It first updates automatically to Full Beta 11 with 2,512 layouts. The next update adds the Beta 12 tools. To go straight to Beta 12, install the full package from vargov.ru over the starter.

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

Dimensions and density determine the element count in a new composition. The custom range of 1 to 1,500 elements applies to Full Beta 12 and to the Full Beta 11 starter from 3ddd. Older scenes may retain their original limits. If space is tight, enlarge the zone, reduce the count or use smaller elements.

<a id="rotation"></a>

## Orientation and rotation

Open “Element placement” and choose “Vertical”, “Horizontal” or “Mix”. For rotation, select “Random”, “Radial” or “Rows”. Available options depend on the model.

Select a rotation pattern, an X, Y or Z axis and angles between −180° and 180°. The start angle must be no greater than the end angle. The arrows control direction.

With a fixed orientation, rotation is limited to a plane. If fittings intersect, restore the previous values and change one setting at a time.

<a id="g4"></a>

## Optional G4 lamps

If the product and selected sizes support G4 lamps, enable “Add G4 lamps to the composition”. For a new composition, enter 1 to 500 extra lamps in the G4 field, subject to available space. When editing an older scene, check the limit shown for that field.

For an existing composition, select a part or the central cube and click “Edit selected” first. In Parameters enable “Add G4 lamps to the composition”, set the G4 count, check the preview and click “Apply”. While “Edit selected” is still visible, the panel count is for the next placement.

The G4 count is separate from the main element count. The panel shows 2 W per extra G4 lamp. This figure covers only the additional lamps.

To remove the extra lamps, switch the option off while editing and apply the change. The main elements stay in place.

<a id="authors"></a>

## Designer compositions and ready models

When a gallery is available, click “Original compositions”. In the “Composition shape” section this tile spans three standard cells. For a ready-made model, look below the photo. If you are editing, save or discard the current changes first.

In the embedded gallery, select a thumbnail and check the variant number. Click the placement button and pick the indicated surface. “Back to settings” keeps the placed composition in the scene.

Designer presets preserve the original dimensions and arrangement. To change dimensions, use the adjustable mode if available for your model. A ready model may offer placement only.

If a preset is missing after installation from 3ddd, check your internet connection and allow the free update to expand the gallery from 1,200 to 2,512 presets. You can also install the complete package directly from vargov.ru. When a product has no built-in presets, the “3ddd ↗” button opens an external collection. The platform’s download terms apply.

Full Beta 12 includes original layouts for 214 products. The 3ddd starter covers 213 products before the first update.

<a id="edit"></a>

## Move, save and edit again

1. Move the composition as a unit along the ceiling plane. Check the mounts and lowest point in a side view after changing the height or offset.
2. For an adjustable composition, click “Apply”, then save the MAX scene. After reopening, select one component or its root and click “Edit selected”.
3. “Cancel” or closing the window before applying removes a new preview. When editing an existing composition, cancellation restores its previous settings. Max also tracks individual changes in Undo and Redo.
4. Reselect after Ctrl+Z. Changing the set of parts can rebuild geometry. Finish the layout before making manual edits to parts or materials. Keep a copy of the original scene.

<a id="corona"></a>

## Materials and rendering in Corona

Check that Corona is installed for your Max release. In Render Setup choose Corona, set the camera, light the interior and adjust exposure. Start with a small test render.

Full Beta 12 includes self-contained Corona materials for new compositions. Built-in 3ds Max maps replace external bitmap textures. Cables, wires and ceiling mounts have standard material presets. Emissive parts use CoronaLightMtl. Existing scenes are not rebuilt automatically.

To adjust a finish or brightness, sample the part in the 3ds Max Material Editor. Procedural patterns and reflections can differ from the original render. If you see Missing DLL, check that Corona is compatible with your version of 3ds Max.

<a id="quote"></a>

## Request a quote

1. Expand “Request a quote”. Check the draft, article code and dimensions or preset number. The selected configuration and quantity matter for pricing.
2. Choose Telegram, WhatsApp, MAX or email. In MAX, paste the prepared text from the clipboard. Review the recipient and message before sending it yourself.
3. The team quotes each project individually. Production and installation require an approved technical specification. Contact info@vargov.ru for plug-in support.

<a id="troubleshooting"></a>

## Troubleshooting picking, editing and toolbar issues

If you see “Finish picking the ceiling point first”, press Esc or right-click, wait for the dialog to return and finish the current action. If this repeats in an older build, save the scene, restart Max and install full Beta 12.

If the point is unsuitable, the plug-in returns to settings with a hint. Click the pick button again. Use a horizontal ceiling for pendants, a flat vertical wall for wall lights and a level floor for floor lamps. Check object snaps and make sure nothing blocks the surface. Press Esc or right-click to cancel.

If the icon is missing, press X and search for Vargov 3D. Make sure you installed the MZP in the active Max profile. Save and restart Max if the old icon persists.

If editing is unavailable, select one part of an adjustable composition created with this version. If you changed the hierarchy, added modifiers or animated parts, use a copy saved before those changes. Check that Undo is enabled.

Try to reproduce the issue in an empty scene with a Plane. Send support the Max, Corona and plug-in versions, edition, settings, viewport, snap state and exact error. Remove personal data from screenshots.

<a id="update"></a>

## Update, uninstall and usage terms

If you have 3ddd Edition Beta 8 or an earlier marketplace edition, install Beta 12 manually. Full Beta 9–11 receive updates from vargov.ru. Full Beta 8 needs GitHub access. For a manual update, save a copy of the scene, finish placement or editing, and close the plug-in window. Extract the ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a 3ds Max viewport in the same profile. You can leave the previous installation in place.

Automatic updates are enabled by default in the Full Beta 11 starter from 3ddd. When you open the plug-in, it checks vargov.ru in the background and tries GitHub if the server is unavailable. It verifies the signature on the update metadata and the ZIP and MZP checksums. Once the download finishes, close and reopen the plug-in window. The first successful update expands the gallery from 1,200 to 2,512 presets at no charge. Your installed presets remain available offline. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max.

To remove the plug-in, open it, press F11, run Vargov3D_Uninstall() in MAXScript Listener and confirm. Restart Max. Placed objects remain in saved scenes.

The plug-in is free for personal and commercial visualization. Resale and separate redistribution of models are prohibited. Use the ZIP linked in this guide.

After the first 3ddd starter update, check the version in the title bar. Full Beta 11 will receive Beta 12 on its next update. To skip the intermediate step, install Full Beta 12 manually in the same Max profile.

<a id="tools"></a>

## What’s new in Beta 12 and where to find Tools PRO

Expand “Tools” with the PRO badge in the main window. All tools come with the full Beta 12 installer at no extra cost or download.

Open “Vargov®Design catalogue” to search by product code, name or filters. Choose “By photo” or drop an image into the window to find similar models. Click the star to save a favourite. The Recent tab lists your latest selections.

To try a different product, select an adjustable composition, click “Replace model” and choose another adjustable model. Check the element sizes and extra G4 lamps. “Composition variant” rearranges the elements while preserving the product code, shape and overall dimensions. For an existing composition, click “Edit selected” first and “Apply” after reviewing the result.

The same section lets you place a pendant above an object, open a layout in the configurator, apply a link and save a PDF specification. Viewport controls are always at the bottom of the window.

<a id="placement"></a>

## Place a pendant above a table or kitchen island

1. Finish the current placement with “Apply” or “Cancel”. Choose an adjustable pendant. Select a single object with geometry in the scene, such as a table. Expand Tools PRO and click “Place above object”.
2. Check the object name, dimensions and angle under the button. Set the composition length and width, bottom clearance above the object and approximate ceiling gap.
3. Click “Pick horizontal ceiling” and indicate a horizontal surface above the object. The plug-in calculates the height and centres the composition over the object. Check clearance in a side view and click “Apply”.

<a id="links"></a>

## Transfer a layout between the configurator and 3ds Max

Choose “Share configuration” on https://vargov.design/. To place a new composition, paste the link into the Article field and pick a placement point.

To change an existing adjustable composition, select it, expand Tools PRO and open “Link from configurator”. Paste a supported link and click “Apply” below the field. Review the layout and finish editing with “Apply” at the bottom of the window.

To view a compatible layout from Max in a browser, click “Open in configurator”. Use “Share configuration” on the website to copy the link.

<a id="viewport"></a>

## Viewport visibility and the central cube

Select a composition or one of its parts. While editing, the settings affect the current composition. Find “Viewport visibility” above the bottom buttons.

Enable “Bounding boxes” for a simpler display or “Hide cables and wires” to inspect the arrangement. You can enable both at once. These options affect the viewport only and leave the render unchanged.

Select the central cube to select a composition. In the top view, the logo and product code next to it help identify the model in the scene.

<a id="pdf"></a>

## Save a project specification as a PDF

1. Check the Vargov®Design compositions in the scene and finish editing. Select RU or EN. Expand Tools PRO and click “Specification PDF”.
2. Review the suggested file name with the product code and choose a folder. Each recognised composition has its own page. Check the element counts, dimensions and available links to the layouts.
3. Use this PDF to discuss the project and request a quote. Agree on a technical brief with the factory before production and installation.

<a id="mcp"></a>

## Get help in Claude and ChatGPT

In a chat connected to Vargov®Design, ask for the complete 3ds Max plug-in guide or help with a specific step. Supply the product code, preset ID and version from the title bar. Select 3ddd Edition for the starter gallery. To get the new tools and the layout assignments in Full Beta 12, let the 3ddd starter update twice or install Beta 12 manually.

Try “How do I install the MZP?”, “Why can’t I pick the ceiling in 3ds Max?”, “Does my model support extra G4 lamps in the plug-in?” or “How do I edit the composition after reopening a MAX file?”.

The remote server is https://vargov.ru/api/mcp. Use ask_brand for help. In a local build from Vargov MCP source, use max_plugin_guide. The chat can guide you through Max. It does not install the plug-in or edit your scene.

For a separate FBX or IFC4 model, request a configurator export with dimensions. The MZP is an installer for the plug-in.

## Verify the complete download from vargov.ru

Size in bytes — 419342865

ZIP SHA-256 `16bc492204d40ab05b4eefa348c868847c058d78f93589da44f1e1626d184e9c`

MZP SHA-256 `384cde2503d0095ec4497c458bab06c6803ed10e4e166173e772e0b48ec39324`

## Starter package from 3ddd and 3dsky · Full Beta 11

The first download installs the full Beta 11 gallery. Close and reopen the plug-in window once the download completes. The next update brings Beta 12. To go straight to Beta 12, install the full download above in the same 3ds Max profile. To disable automatic downloads, set VARGOV3D_AUTOUPDATE=0 before starting 3ds Max.

Vargov-3D-3ddd.zip · 208422038 bytes

ZIP SHA-256 `b9304ffe67935a72cf7b2bf83b0b3e3657133f2691bf45d4eb7eee3ec7f9c87e`

MZP SHA-256 `8da5512a313abf482e641ab88ad3e66cc2c228a24ca9dab096ed22ee1738d1d5`

[info@vargov.ru](mailto:info@vargov.ru)
