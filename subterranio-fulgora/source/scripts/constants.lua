local boron_chunk_graphics = require("__subterranio-assets__.fulgora.graphics.boron-chunk.boron-chunk")
local boron_powder_graphics = require("__subterranio-assets__/fulgora/graphics/boron-powder/boron-powder.lua")

local diamond_image_path = "__subterranio-fulgora__/graphics/entity/diamond.png"
local diamond_image_size = 256

local subterrain_pressure = 5001
local subterrain_gravity = 8
local subterrain_magnetic_field = 99

return {
    boron_chunk_path = boron_chunk_graphics.path,
    boron_chunk_size = boron_chunk_graphics.image_width,
    boron_powder_path = boron_powder_graphics.path,
    boron_powder_size = boron_powder_graphics.image_width,
    cobalt_ore_path = "__subterranio-fulgora__/graphics/entity/cobalt-ore.png",
    cobalt_ore_size = 256,
    cobalt_plate_path = "__subterranio-fulgora__/graphics/entity/cobalt-plate.png",
    cobalt_plate_size = 256,
    diamond_image_path = diamond_image_path,
    diamond_image_size = diamond_image_size,
    electromagnet_path = "__subterranio-fulgora__/graphics/entity/electromagnet.png",
    electromagnet_size = 256,
    electrostatic_shielding_path = "__subterranio-fulgora__/graphics/entity/electrostatic-shielding.png",
    electrostatic_shielding_size = 256,
    holmium_cabling_path = "__subterranio-fulgora__/graphics/entity/holmium-cabling.png",
    holmium_cabling_size = 256,
    induction_science_pack_path = "__subterranio-fulgora__/graphics/entity/induction-science-pack.png",
    induction_science_pack_size = 256,
    magnetic_bearings_path = "__subterranio-fulgora__/graphics/entity/magnetic-bearings.png",
    magnetic_bearings_size = 256,
    magnetic_casing_path = "__subterranio-fulgora__/graphics/entity/magnetic-casing.png",
    magnetic_casing_size = 256,
    magnetic_packaging_path = "__subterranio-fulgora__/graphics/entity/magnetic-packaging.png",
    magnetic_packaging_size = 256,
    magnetic_shielding_path = "__subterranio-fulgora__/graphics/entity/magnetic-shielding.png",
    magnetic_shielding_size = 256,
    neodymium_path = "__subterranio-fulgora__/graphics/entity/neodymium.png",
    neodymium_size = 256,
    neodymium_magnet_path = "__subterranio-fulgora__/graphics/entity/neodymium-magnet.png",
    neodymium_magnet_size = 256,
    neodymium_powder_path = "__subterranio-fulgora__/graphics/entity/neodymium-powder.png",
    neodymium_powder_size = 256,

    subway_starmap_icon_path = "__subterranio-fulgora__/graphics/entity/mineshaft.png",
    subway_starmap_icon_size = 512,

    fulgoran_subway_tint = { r= 0.8, g = 0.2, b = 0.6, a = 1.0 },

    diamond_tint_icon_color = {r= 0.6, g = 0.6, b = 1.0, a = 1.0},
    diamond_tech_overlay_icon = {icon = diamond_image_path, icon_size = diamond_image_size, scale = 0.15, shift = {26, 26}},

    damaged_packaging_return_change = 0.1,
    undamaged_packaging_return_change = 0.05,

    subterrain_pressure = subterrain_pressure,
    subterrain_gravity = subterrain_gravity,
    subterrain_magnetic_field = subterrain_magnetic_field,

    cave_scaffolding_image_path = "__subterranio-fulgora__/graphics/entity/cave-scaffolding.png",
    cave_scaffolding_image_size = 256,
}
