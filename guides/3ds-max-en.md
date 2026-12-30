# Vargov®Design PRO for 3ds Max and Corona — user guide

Windows · 3ds Max 2020–2025 · 2026–2027 experimental · Beta 13 · 23 December 2026

[Latest guide on GitHub](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-EN.md) · [Download ZIP, 419 MB](https://vargov.ru/models/3ds-max/beta.13/Vargov-3D-Setup.zip) · [Plug-in page](https://vargov.ru/en/3ds-max) · [Video chapters](https://vargov.ru/en/video) · [3ddd Edition](https://3dsky.org/3dmodels/show/vargov-r-design-dlia-3ds-max-2020-2027-corona) · [Русский](https://github.com/vargov3-spec/vargov-mcp/blob/main/integrations/3ds-max/GUIDE-RU.md)

## Contents

1. [Your first composition in 3ds Max](#start)
2. [Install and open](#install)
3. [Compatibility and tested versions](#requirements)
4. [Full edition and 3ddd Edition](#editions)
5. [Catalogue, photo search and favourites](#catalog)
6. [Pick a ceiling, wall or floor](#ceiling)
7. [Dimensions, height and ceiling offset](#dimensions)
8. [Shape and density](#shapes)
9. [Orientation and rotation](#rotation)
10. [Optional G4 lamps](#g4)
11. [Designer compositions and ready models](#authors)
12. [Inspect settings, edit and save](#edit)
13. [Materials and rendering in Corona](#corona)
14. [What’s new in Beta 13 and why Tools PRO is disabled](#tools)
15. [Project, rooms and composition variants](#project)
16. [Replace a model or designer preset in place](#replace)
17. [Place a new or existing pendant above a table or island](#placement)
18. [Finished floor and locking the bottom height](#floor)
19. [Transfer a layout between the configurator and 3ds Max](#links)
20. [Bounding boxes, outline and hiding mounts](#viewport)
21. [Open, save or share a PDF specification](#pdf)
22. [Request a quote](#quote)
23. [Troubleshooting picking, editing and toolbar issues](#troubleshooting)
24. [Update, uninstall and usage terms](#update)
25. [Get help in Claude and ChatGPT](#mcp)

<a id="start"></a>

## Your first composition in 3ds Max

1. Save a copy of your scene. Open Vargov 3D and click “Choose a SKU from the Vargov®Design catalogue” at the top. This works even in an empty scene. The plug-in builds objects with Corona materials directly in 3ds Max.
2. Type a product code in the catalogue search, choose a card and click “Select” with the code. For an adjustable composition, open “Parameters” and “Composition shape”. If you see only thumbnails, choose a preset.
3. For your first pendant, create a horizontal Plane at ceiling height. Click “Pick a point on the ceiling” and click inside the Plane. Wait for the model to load and check the lowest point in a side view.
4. For an adjustable composition, click “Apply”. Save the MAX file. You can now use Tools PRO to manage the project, position a pendant over an object and prepare a specification.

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

Full Beta 13 supports 449 articles. Of these, 340 are adjustable, 44 are ready to place and 65 are available only through the gallery. The 2,512 designer compositions cover 214 articles. Some of those articles also have adjustable models. The 340 adjustable products offer 995 element size options in total.

The Full Beta 11 starter on 3ddd and 3dsky includes all 449 products, 21 shapes and 1,200 original layouts for 213 products. It first updates automatically to Full Beta 11 with 2,512 layouts. The next update adds the Beta 13 tools. To go straight to Beta 13, install the full package from vargov.ru over the starter.

The plug-in catalogue contains 449 models. The MCP reference covers 629 website codes. Supply the exact code to check availability, settings, element sizes and preset IDs for your edition.

<a id="catalog"></a>

## Catalogue, photo search and favourites

1. Click “Choose a SKU from the Vargov®Design catalogue” at the top of the window. Enter the full code, part of the number or the product name. Narrow the results by purpose, installation, material, colour and size.
2. For photo search, click the icon to the right of the search box and choose a file, or drag a photo into the catalogue window. The search runs on your computer. Compare the results with your reference.
3. Click the heart in the top right of a card to save the model to your favourites. A filled heart marks a saved model. Click it again to remove the model. Recent lists your latest selections.
4. If the card is missing, reset the filters, switch to All and check the full code including any suffix. Choose a card, review the photo, size and available layouts and confirm with the button bearing its code.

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

Dimensions and density determine the element count in a new composition. The custom range of 1 to 1,500 elements applies to Full Beta 13 and to the Full Beta 11 starter from 3ddd. Older scenes may retain their original limits. If space is tight, enlarge the zone, reduce the count or use smaller elements.

<a id="rotation"></a>

## Orientation and rotation

Open “Element placement” and choose “Vertical”, “Horizontal” or “Mix”. For rotation, select “Random”, “Radial” or “Rows”. Available options depend on the model.

Choose an available X, Y or Z axis. Some models also offer XYZ. The range depends on the product settings. It is usually −180° to 180°. For some models with the configurator defaults, it extends from −360° to 360°. When setting angles manually, keep the start angle at or below the end angle.

A fixed orientation hides the orientation selector. Rotation may still be available. Use the enabled axes and direction buttons. If fittings intersect, restore the previous values and change one setting at a time.

<a id="g4"></a>

## Optional G4 lamps

If the product and selected sizes support G4 lamps, enable “Add G4 lamps to the composition”. For a new composition, enter 1 to 500 extra lamps in the G4 field, subject to available space. When editing an older scene, check the limit shown for that field.

For an existing composition, select a part or its outline. Click “Edit” next to the product code or “Edit selected” if that label is shown. In Parameters enable “Add G4 lamps to the composition”, enter the G4 count and check the preview. Click “Apply”. Selecting a composition alone only displays its settings.

The G4 count is separate from the main element count. The panel shows 2 W per extra G4 lamp. This figure covers only the additional lamps.

To remove the extra lamps, switch the option off while editing and apply the change. The main elements stay in place.

<a id="authors"></a>

## Designer compositions and ready models

Select a composition or choose a product from the catalogue. Under “Composition shape” click “Original compositions”. For a ready model, look below the photo. Check the code in the “Author compositions” gallery title. Finish or cancel any edits to another composition first.

Choose a thumbnail and check the preset ID, dimensions and element count. To add a separate composition, click the point selection button and pick a surface. To replace an existing pendant, use “Replace in place” when available.

Designer presets preserve the original dimensions and arrangement. To change dimensions, use the adjustable mode if available for your model. A ready model may offer placement only.

The 3ddd starter includes 1,200 presets. The first free update to Full Beta 11 brings the total to 2,512. For the current set of presets, wait for the next update to Full Beta 13 or install it manually from vargov.ru. If no presets are built in, “3ddd ↗” opens an external collection under the platform’s terms.

Full Beta 13 includes presets for 214 products. The 3ddd starter covers 213. The same total can cover a different mix of products. When comparing galleries, check the version in the plug-in title, the full product code and the preset ID. Full-edition counts and preset lists in this guide refer to Beta 13.

<a id="edit"></a>

## Inspect settings, edit and save

1. Select a part, the central cube or the visible outline of one composition. The plug-in shows its code and available settings. Clearing the selection hides those settings. Choose a code from the catalogue to start a new composition.
2. To change a placed model, click “Edit” with its code or “Edit” in its room row. Fixed layouts have no editable parameters. To add another composition, click “Create new”, choose a product in the catalogue, set its parameters and pick a placement point.
3. Check the changes in the viewport. “Apply” commits them to the scene. “Cancel” restores the previous settings or removes a new preview. Closing the window during editing offers “Continue editing”, “Discard changes” and “Apply changes and close”.
4. Save the MAX file itself. After reopening, select the composition and click “Edit”. Reselect it after Undo or Redo. Manual changes to the hierarchy, geometry or modifiers can prevent further plug-in edits.

<a id="corona"></a>

## Materials and rendering in Corona

Check that Corona is installed for your Max release. In Render Setup choose Corona, set the camera, light the interior and adjust exposure. Start with a small test render.

Full Beta 13 includes self-contained Corona materials for new compositions. Built-in 3ds Max maps replace external bitmap textures. Cables, wires and ceiling mounts have standard material presets. Emissive parts use CoronaLightMtl. Existing scenes are not rebuilt automatically.

To adjust a finish or brightness, sample the part in the 3ds Max Material Editor. Procedural patterns and reflections can differ from the original render. If you see Missing DLL, check that Corona is compatible with your version of 3ds Max.

<a id="tools"></a>

## What’s new in Beta 13 and why Tools PRO is disabled

Tools PRO is included in the free full edition. It becomes active when the scene contains at least one Vargov®Design composition. In an empty scene, use the catalogue button at the top, place your first composition and finish placement.

Select a composition to inspect its settings. Open “Project, rooms, compositions” to name the rooms. In the relevant row, click “Edit” for settings, the “Composition variant” circular arrow for another arrangement or “Replace model” to choose a model or designer preset.

“Place above object” lets you create a pendant or move an existing one. “Select floor plane” sets the finished floor level. “Specification and pricing” lets you open, save or share a PDF for one composition or the whole project.

To exchange links, open Tools PRO and choose “Open in configurator” or “Link from configurator”. Viewport visibility is at the bottom of the main window.

<a id="project"></a>

## Project, rooms and composition variants

1. After placement, open Tools PRO → “Project, rooms, compositions”. Enter a project name and name the room in each row. If the scene has changed, click “Refresh”.
2. Click the number and product code on the left to select that exact item in the scene. This distinguishes identical models in different rooms. Click “Edit” in the same row to adjust it.
3. For an adjustable composition, the “Composition variant” circular arrow generates a new arrangement with the same product, shape and dimensions. Wait for the viewport to update and click “Apply” or “Cancel”.
4. Click “Save names”, then save the MAX file. Check the numbers, names and contents before exporting the project specification.

<a id="replace"></a>

## Replace a model or designer preset in place

1. You can replace an editable composition or a designer preset previously installed with “Replace in place”. The button is unavailable for a fixed preset placed as a separate composition.
2. Finish the current edit. Open Tools PRO → “Project, rooms, compositions”. In the pendant’s row, click “Replace model”. Check the product code and room.
3. To use a preset, choose a card and click “Author compositions” with the product code. For the same code you can also select the pendant in the scene and open “Composition shape” → “Original compositions”.
4. Select a compatible ceiling preset and review its dimensions. Click “Replace in place” to keep the ceiling point, rotation and room. The point picker is hidden in “Replace model” mode. To place a separate composition, open “Composition shape” → “Original compositions” and click “Pick a point on the ceiling”.
5. Designer layouts have fixed dimensions and arrangements. To adjust settings again, click “Replace model” in the same row and choose an available editable version. Check element sizes and extra G4 lamps after changing a model. Click “Apply” if editing is active.

<a id="placement"></a>

## Place a new or existing pendant above a table or island

1. Finish editing with “Apply” or “Cancel”. If Tools PRO is disabled, place your first composition from the catalogue.
2. To move an existing pendant, select one table or island in the scene. Open Tools PRO → “Place above object”. Check the furniture name and dimensions. Click “Composition in scene” and pick a part of the pendant. You do not need to choose its code again.
3. The pendant moves to the centre and aligns with the object’s long side. Its dimensions, ceiling elevation, bottom height and room stay the same. The move is blocked if the pendant overlaps the furniture vertically. Check clearance in a side view.
4. For a new pendant, choose an adjustable product from the catalogue and select the furniture. In “Place above object” set the length, width, bottom clearance above the furniture and approximate ceiling gap. Click “Place new”, pick a horizontal ceiling plane, check the result and click “Apply”.

<a id="floor"></a>

## Finished floor and locking the bottom height

1. In a scene containing a composition, open Tools PRO → “Select floor plane” and pick a horizontal finished floor surface. The button shows the elevation of that plane. “Floor · 0 mm” means the floor is at scene zero.
2. While editing an adjustable pendant, enable “Lock bottom height”. Enter the distance from the finished floor to the lowest point in millimetres. Changing the cloud height recalculates the ceiling offset. Check the side view and click “Apply”.
3. If the floor moves or is deleted, pick the plane again or unlock the height. “Reset” clears a preliminary floor selection. Floor elevation is measured from scene zero. Bottom height is measured from the chosen floor.

<a id="links"></a>

## Transfer a layout between the configurator and 3ds Max

1. Click “Share configuration” on https://vargov.design/. For a new composition, open the catalogue at the top of the plug-in window and paste the link into the search box. Review the settings and choose the placement point.
2. To change an existing adjustable composition, select it, expand Tools PRO and open “Link from configurator”. Paste a supported link and click “Apply” below the field. Review the layout and finish editing with “Apply” at the bottom of the window.
3. To go back to the website, select a scene composition with an available link and click “Open in configurator”. If the button prompts you to select a composition, click a part in the scene or the code in the project list and try again.

<a id="viewport"></a>

## Bounding boxes, outline and hiding mounts

Select a composition or one of its parts. Find “Viewport visibility” at the bottom of the window. “Bounding boxes” shows one box per assembled element, including the lamp and metal parts.

“Hide cables and wires” also hides the ceiling mounts. An overall outline runs from the bottom of the pendant to the ceiling. Its plan is square, rectangular, circular or oval according to shape and proportions. Individual parts may project beyond the nominal layout dimensions.

Hover over a grey outline edge in a viewport and click to select the whole composition. In the current session this also works after closing the plug-in window. If the outline is missing, check helper visibility and try selecting the central cube or a part.

Both options can be enabled together. They affect the viewport. The original elements, cables and mounts remain in the render.

<a id="pdf"></a>

## Open, save or share a PDF specification

1. Finish placement. If an edit is active, click “Apply”. After placing a fixed layout, click “Back to settings”. Check the project and room names. Choose RU or EN. Open Tools PRO → “Specification and pricing”.
2. For one item, select it in the scene or click the product code in the room row and choose “Selected composition”. Choose “Entire project” to include all recognised compositions in the project.
3. Click “Open PDF” to review the document or “Save PDF” to choose a folder. Check the item numbers, rooms, codes, dimensions and element counts. The photo illustrates the product. The diagrams reflect the scene geometry. A QR code is included when an exact link is available.
4. “Share PDF” opens Windows Share. You can also drag the button into a chat or email if the application accepts files. Agree on a separate technical brief with the factory for production and installation.

<a id="quote"></a>

## Request a quote

1. Open Tools PRO → “Specification and pricing”. Choose “Selected composition” or “Entire project”. Click “Open PDF” and check the contents.
2. Choose Telegram, WhatsApp, MAX or email. Paste the copied PDF into the chat. For email, check the recipient and attachment. If the app does not open or the file is missing, save the PDF and attach it manually to a message to info@vargov.ru.
3. Add your pricing question and send the message yourself. The factory will prepare the quote.

<a id="troubleshooting"></a>

## Troubleshooting picking, editing and toolbar issues

If the window disappears after “Place new”, Max is waiting for a point. Click “Cancel” on the small panel, press Esc with Max in focus or right-click. Clicking the plug-in icon again during point selection also restores the window. If the model is already loading, wait for it to finish.

If a surface cannot be picked, check snaps and obstructing objects. Pick a horizontal ceiling face for a pendant, a vertical wall for a wall light or a level floor for a floor lamp. After the hint, click the pick button again.

If the point is unsuitable, the plug-in returns to settings with a hint. Click the pick button again. Use a horizontal ceiling for pendants, a flat vertical wall for wall lights and a level floor for floor lamps. Check object snaps and make sure nothing blocks the surface. Press Esc or right-click to cancel.

If the icon is missing, press X and search for Vargov 3D. Make sure you installed the MZP in the active Max profile. Save and restart Max if the old icon persists.

If editing is unavailable, select one part of an adjustable composition created with this version. If you changed the hierarchy, added modifiers or animated parts, use a copy saved before those changes. Check that Undo is enabled.

Try to reproduce the issue in an empty scene with a Plane. Send support the Max, Corona and plug-in versions, edition, settings, viewport, snap state and exact error. Remove personal data from screenshots.

<a id="update"></a>

## Update, uninstall and usage terms

The current full version is Beta 13. For a manual update, save a copy of the scene, finish picking or editing and close the plug-in window. Extract the full ZIP from vargov.ru and drag Vargov-3D-Setup.mzp into a viewport in the same Max profile. Leave the previous installation in place. Use manual installation for early 3ddd Editions. Full Beta 8 requires GitHub for updates. Full editions from Beta 9 onwards check vargov.ru.

Automatic updates are enabled by default in the Full Beta 11 starter from 3ddd. When you open the plug-in, it checks vargov.ru in the background and tries GitHub if the server is unavailable. It verifies the signature on the update metadata and the ZIP and MZP checksums. Once the download finishes, close and reopen the plug-in window. The first successful update expands the gallery from 1,200 to 2,512 presets at no charge. Your installed presets remain available offline. To disable automatic updates, set the Windows environment variable VARGOV3D_AUTOUPDATE=0 and restart 3ds Max.

To remove the plug-in, open it, press F11, run Vargov3D_Uninstall() in MAXScript Listener and confirm. Restart Max. Placed objects remain in saved scenes.

The plug-in is free for personal and commercial visualization. Resale and separate redistribution of models are prohibited. Use the ZIP linked in this guide.

To upgrade from Full Beta 12 to Beta 13, close and reopen the plug-in after the background download. Check the window title. The 3ddd starter installs Full Beta 11 first and then Beta 13 on the next update. To skip the intermediate step, install Full Beta 13 manually.

<a id="mcp"></a>

## Get help in Claude and ChatGPT

In a chat connected to Vargov®Design, ask for the complete 3ds Max plug-in guide or help with a specific step. Supply the product code, preset ID and version from the title bar. Select 3ddd Edition for the starter gallery. To get the new tools and the layout assignments in Full Beta 13, let the 3ddd starter update twice or install Beta 13 manually.

Try “Why is Tools PRO disabled in the 3ds Max plug-in?”, “How can I replace a pendant with a preset in the plug-in?”, “How do I move an existing pendant over a table in 3ds Max?” or “How can I export a project PDF from the plug-in?”.

The remote server is https://vargov.ru/api/mcp. Use ask_brand for help. In a local build from Vargov MCP source, use max_plugin_guide. The chat can guide you through Max. It does not install the plug-in or edit your scene.

For a separate FBX or IFC4 model, request a configurator export with dimensions. The MZP is an installer for the plug-in.

## Beta 15 · local test build dated 30 December 2026

Check the Vargov 3D window title. The public download is Full Beta 13 dated 23 December with 449 codes and 2,512 presets. There is no public installer or automatic update to Beta 15 yet.

The local Beta 15 build has 473 codes and 2,766 designer presets. It adds three in-scene alternatives, links to a project item in VargovDesign.pro and keeps the H2 ceiling gap when replacing an adjustable preset.

H2 measures the gap in millimetres from the ceiling to the top of an adjustable suspended composition. Check it after replacement and on the specification. Fixed models retain their mounting geometry.

## Compare three options in local Beta 15

In a copy of the scene, select a table, staircase or target area below a level ceiling. Open Tools PRO and choose Suggest a composition. Check the target size and ceiling height. The shortlist depends on available presets and the viewing angle.

Switch between the options at one location. Check furniture clearance and walking space. Each option uses one product code. Extra LEDs are counted separately.

Choose Cancel to remove the preview. With a project item selected, use Keep and link. Send 3 variants to project sends alternatives for comparison. The active project item stays in place until an option is explicitly applied.

## Link to VargovDesign.pro in local Beta 15

The local portal and Max run on the same computer. Open the room in the original browser. Choose “В 3ds Max” in the project, then pick the mounting point in Max. Press Esc or right-click to cancel picking.

For an existing composition, open “Примерка и сравнение” in the project. If no code is visible, use “Связать с Max”. Select a part in Max, open Project link, refresh the list and match the project, room and eight-character code.

Linking alone sends no changes. Check the code, preset, dimensions and H2. Choose Save to project and wait for confirmation from the portal. If the tab was closed, reopen it in the original browser. Compare both versions before resolving conflicts.

## 24 new product codes and 254 designer presets

These entries are in the catalogue and local Beta 15. Full Beta 13 and the starter archive do not include them. Use the full code including its suffix and the exact preset ID. The 260 photos include additional angles.

[All 24 codes with dimensions and mounting types](https://github.com/vargov3-spec/vargov-ai-kb/blob/main/guides/catalog-2026-12/catalog24.md)

## Verify the complete download from vargov.ru

Size in bytes — 419402466

ZIP SHA-256 `5e90b4cf2a45e2524562e7ad91adba24a9aa8a94472f61cedd13694e1ddac868`

MZP SHA-256 `7d6b77982e0c544cbfdfb5ae750fdec84529f412c71d3baef2df79398c354308`

## Starter package from 3ddd and 3dsky · Full Beta 11

The first download installs the full Beta 11 gallery. Close and reopen the plug-in window once the download completes. The next update brings Beta 13. To go straight to Beta 13, install the full download above in the same 3ds Max profile. To disable automatic downloads, set VARGOV3D_AUTOUPDATE=0 before starting 3ds Max.

Vargov-3D-3ddd.zip · 208422038 bytes

ZIP SHA-256 `b9304ffe67935a72cf7b2bf83b0b3e3657133f2691bf45d4eb7eee3ec7f9c87e`

MZP SHA-256 `8da5512a313abf482e641ab88ad3e66cc2c228a24ca9dab096ed22ee1738d1d5`

[info@vargov.ru](mailto:info@vargov.ru)
