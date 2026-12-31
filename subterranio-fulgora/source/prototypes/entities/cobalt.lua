local constants = require("scripts.constants")
local item_sounds = require("__base__.prototypes.item_sounds")
local cobalt_ore_graphics = require("__subterranio-assets__/fulgora/graphics/cobalt-ore/cobalt-ore.lua")
local cobalt_plate_graphics = require("__subterranio-assets__/fulgora/graphics/cobalt-plate/cobalt-plate.lua")

local ore_item = {
    type = "item",
    name = "cobalt-ore",
    icon = cobalt_ore_graphics[1].path,
    icon_size = cobalt_ore_graphics[1].image_width,
    pictures = {
        { size = cobalt_ore_graphics[1].image_width, filename = cobalt_ore_graphics[1].path, scale = 32 / cobalt_ore_graphics[1].image_width },
        { size = cobalt_ore_graphics[2].image_width, filename = cobalt_ore_graphics[2].path, scale = 32 / cobalt_ore_graphics[2].image_width },
        { size = cobalt_ore_graphics[3].image_width, filename = cobalt_ore_graphics[3].path, scale = 32 / cobalt_ore_graphics[3].image_width },
        { size = cobalt_ore_graphics[4].image_width, filename = cobalt_ore_graphics[4].path, scale = 32 / cobalt_ore_graphics[4].image_width },
    },
    subgroup = "subterranio-fulgora-intermediate",
    order = "a-[cobalt-ore]",
    inventory_move_sound = item_sounds.resource_inventory_move,
    pick_sound = item_sounds.resource_inventory_pickup,
    drop_sound = item_sounds.resource_inventory_move,
    stack_size = 100,
    weight = 5 * kg
}

local plate_item = {
    type = "item",
    name = "cobalt-plate",
    icon = cobalt_plate_graphics.path,
    icon_size = cobalt_plate_graphics.image_width,
    subgroup = "subterranio-fulgora-intermediate",
    order = "a-[cobalt-plate]",
    inventory_move_sound = item_sounds.resource_inventory_move,
    pick_sound = item_sounds.resource_inventory_pickup,
    drop_sound = item_sounds.resource_inventory_move,
    stack_size = 100,
    weight = 5 * kg
}

local plate_recipe = {
    type = "recipe",
    name = "cobalt-plate",
    enabled = false,
    energy_required = 10,
    ingredients =
    {
        { type = "item", name = "cobalt-ore", amount = 2 },
        { type = "item", name = "calcite",    amount = 2 },
    },
    results = { { type = "item", name = "cobalt-plate", amount = 1 } },
    allow_productivity = true,
    surface_conditions = {
        {
            property = "magnetic-field",
            min = 99,
            max = 99
        }
    }
}

local plate_tech = {
    type = "technology",
    name = "cobalt-plate",
    icons = {
        {
            icon = cobalt_plate_graphics.path,
            icon_size = cobalt_plate_graphics.image_width
        }
    },
    icon_size = 256,
    effects =
    {
        {
            type = "unlock-recipe",
            recipe = "cobalt-plate"
        }
    },
    prerequisites = { "type-1-scrap-recycling" },
    research_trigger = {
        type = "craft-item",
        item = "cobalt-ore",
        count = 1
    }
}

data:extend { ore_item, plate_item, plate_recipe, plate_tech }
