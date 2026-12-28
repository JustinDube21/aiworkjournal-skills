# Identity, scale and geometry before beauty lighting

## Reference packet
- Product configuration, year/material/finish, measurable dimensions; source URL and date, license/authorization, own/approved source files, view angles.
- Establish scale (meters), consistent axes, ground and contact, unit conventions. Use orthographic silhouettes and known landmarks; compare perspective views only with matching focal length/sensor fit/distance. A dimension match is **not** a shape match.
- Use manufacturer CAO only if authorized. For original products, use controlled multi-view photos, measurements or design drawings; distinguish an interpretation from an exact replica. Never take editorial-only stock for advertising without appropriate license.
- Preserve scene and source; keep procedural modeling parameters and seed. Avoid image planes pretending to be actual moving geometry.

## Hard surface audit
- Check silhouette front/rear/profile/three-quarter/top, especially curved transitions; measured landmarks: wheelbase, outer boundaries, wheel centers, windshield/roof, lamp/grille/aperture, handles, seams. Correct the disproportionately important features first.
- Use topology that supports smooth curvature, real panel gaps, thickness, bevels around manufactured edges, weighted normals only where appropriate. Compare clay and stripe/reflection-line tests. Don't hide poor mesh with noise, dark exposures or bloom. Test contact patches and plausible tire deflection; check wheels, hubs, reflections inside wheel arches, shadowed cavities.
- Glass requires believable thickness, interface and interior; correct normals and no overlapping shells/refraction artifacts. Lights must have real layered components and controlled emission, not blobs. Keep branded text and markings sharp and stable.
- Product-specific: watch hands rotate about actual axes, glass and bezel thickness, crown, case/polish/brushing and specular highlights; liquids require volume/meniscus/gravity and realistic surface/environment response; fabric/skin require correct weave/scale and non-waxy reflection; packaging must keep typography and seams consistent across shots.
- Review geometry at multiple distances and render an animated light strip. For a vehicle, local normal-angle metric may expose a pinch, but it is not an overall score. For hard surfaces, use adjacent-normal angular changes as a diagnostic on a fixed sampled region; never treat a numeric threshold as a universal requirement.

Gate: check measured landmarks and explain remaining mismatches before any expensive render. For exact replica claims, requires authenticated accurate model and validation against authorized reference, not merely match dimensions.
