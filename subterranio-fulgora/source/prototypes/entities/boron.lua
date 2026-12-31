local boron_chunk_graphics = require("__subterranio-assets__.fulgora.graphics.boron-chunk.boron-chunk")
local boron_powder_graphics = require("__subterranio-assets__/fulgora/graphics/boron-powder/boron-powder.lua")
local item_sounds = require("__base__.prototypes.item_sounds")

local chunk_item = {
    type = "item",
    name = "boron-chunk",
    icon = boron_chunk_graphics.path,
    icon_size = boron_chunk_graphics.image_width,
    subgroup = "subterranio-fulgora-intermediate",
    order = "a-[boron-chunk]",
    inventory_move_sound = item_sounds.resource_inventory_move,
    pick_sound = item_sounds.resource_inventory_pickup,
    drop_sound = item_sounds.resource_inventory_move,
    stack_size = 100,
    weight = 5 * kg
}

local powder_item = {
    type = "item",
    name = "boron-powder",
    icon = boron_powder_graphics.path,
    icon_size = boron_powder_graphics.image_width,
    subgroup = "subterranio-fulgora-intermediate",
    order = "a-[boron-powder]",
    inventory_move_sound = item_sounds.resource_inventory_move,
    pick_sound = item_sounds.resource_inventory_pickup,
    drop_sound = item_sounds.resource_inventory_move,
    stack_size = 100,
    weight = 5 * kg
}

local powder_recipe = {
    type = "recipe",
    name = "boron-powder",
    enabled = false,
    energy_required = 10,
    categories = { "advanced-crafting" },
    ingredients =
    {
        { type = "item",  name = "boron-chunk",    amount = 5 },
        { type = "fluid", name = "sulfuric-acid", amount = 200 }
    },
    results = { { type = "item", name = "boron-powder", amount = 100 } },
    allow_productivity = true,
    surface_conditions = {
        {
            property = "magnetic-field",
            min = 99,
            max = 99
        }
    }
}

local powder_tech = {
    type = "technology",
    name = "boron-powder",
    icons = {
        {
            icon = boron_powder_graphics.path,
            icon_size = boron_powder_graphics.image_width
        }
    },
    icon_size = 256,
    effects =
    {
        {
            type = "unlock-recipe",
            recipe = "boron-powder"
        }
    },
    prerequisites = { "type-2-scrap-recycling" },
    research_trigger = {
        type = "craft-item",
        item = "boron-chunk",
        count = 1
    }
}

data:extend { chunk_item, powder_item, powder_recipe, powder_tech }
