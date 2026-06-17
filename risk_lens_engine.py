LENS_RULES = {
    "general": {
        "sugar": 1,
        "fat": 1,
        "sodium": 1
    },

    "diabetic": {
        "sugar": 3,
        "fat": 1,
        "sodium": 1
    },

    "heart_health": {
        "sugar": 1,
        "fat": 3,
        "sodium": 2
    },

    "child_safe": {
        "sugar": 2,
        "fat": 1,
        "sodium": 1
    }
}


def calculate_score(base_score,
                    sugar,
                    fat,
                    sodium,
                    lens):

    weights = LENS_RULES[lens]

    deduction = (
        sugar * weights["sugar"] +
        fat * weights["fat"] +
        sodium * 0.01 * weights["sodium"]
    )

    return max(0, round(base_score - deduction))


print(
    calculate_score(
        68,
        sugar=3,
        fat=12,
        sodium=140,
        lens="heart_health"
    )
)