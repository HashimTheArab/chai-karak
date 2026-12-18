# ![Chai Karak · شاي كرك — A version-controlled recipe for two cups of tea. 2 cups, 15 minutes, 4 unit tests.](Chai-Karak-banner.png)

Two frontier models independently researched the perfect cup of chai karak. They agreed on the tea, disagreed on sugar by a factor of two, and were both disqualified from the taste test.

**[Make two cups](#recipe) · [Phone card](#phone-card) · [Run KarakBench](#karakbench) · [Read the research](RESEARCH.md)**

## Recipe

**2 small cups · 300 ml target · about 15 minutes**

The goal is the cup you get through a car window in Dubai. Strong Assam up front, enough milk to leave a fine ring inside the cup, and cardamom you can smell before the first sip.

### Ingredients

| Ingredient | Amount |
| --- | ---: |
| Water | 260 ml |
| Tea India Assam CTC loose black tea | 7 g (about 1 tbsp) |
| Full-fat unsweetened evaporated milk, preferably Rainbow Original (أبو قوس) | 100 ml |
| White sugar | 24 g (about 2 tbsp) |
| Green cardamom | 4 pods |
| Kashmiri saffron, optional for zafran karak | 4 strands |

### Method

1. **Crack the cardamom.** Split the pods and lightly crush the seeds. Put the seeds, husks, water and sugar in a small saucepan with room for the milk to foam. Bring to a boil, then simmer for 3 minutes.
2. **Brew the tea.** Add the tea and keep it at a gentle boil, uncovered, for 3–4 minutes. Look for a deep reddish brown before adding the milk.
3. **Simmer with milk.** Stir in the evaporated milk and the lightly crushed saffron, if using. As soon as the foam rises, turn down the heat. Simmer uncovered for 3–4 minutes, stirring occasionally, until the tea turns a rich caramel brown.
4. **Strain and pour.** Strain through a fine sieve into a heatproof measuring jug. Aim for about 300 ml. If it reduced too far, add a little hot water. Pour into two small cups with a light layer of foam and serve hot.

### Getting the flavor right

- **Tea.** Look for the small, dark granules of Assam CTC. Their malty flavor comes through the milk. Plain loose Wagh Bakri Premium or Brooke Bond Red Label are alternatives. Weigh the tea if you can, since granule size affects how much fits in a spoon.
- **Milk.** Choose plain, full-fat evaporated milk. Sweetened condensed milk would make this batch much sweeter.
- **Spices.** For classic karak, use cardamom alone. For a floral finish inspired by FiLLi's zafran karak, add the four saffron strands with the milk. Leave ginger, cloves, cinnamon and rose water out of the first batch so you can taste the tea and cardamom clearly.
- **Sweetness.** The full 24 g gives a sweet cafeteria-style cup. For a less sweet batch, start with 12 g and taste before serving.

### Phone card

<a href="Chai-Karak.png"><img src="Chai-Karak.png" width="360" alt="Chai Karak recipe card for 2 small cups in 15 minutes. Crack the cardamom, brew the tea, simmer with milk, strain and pour."></a>

[Save the full-size recipe card to your phone (1200 × 2040 PNG)](https://raw.githubusercontent.com/HashimTheArab/chai-karak/main/Chai-Karak.png)

## KarakBench

[![KarakBench. Can AI beat a one-dirham cup of tea? Two identical paper cups marked 318 and 742. Which one would you order again?](KarakBench.png)](KARAKBENCH.md)

The [reference implementation](https://gulfnews.com/going-out/piping-hot-sweet-karak-chai-is-a-daily-necessity-for-many-in-dubai-1.786176) is a Dubai cafeteria that reported serving 5,000 cups a day at one dirham each. It also has a drive-through, in the sense that you stay in your car.

The test is simple. Get your usual karak, make ours, and have someone pour both into identical coded cups. Taste both before answering one question.

> **Which one would you order again?**

A tie is valid. Correctly identifying the more expensive tea earns no points.

| Evaluation | Status |
| --- | --- |
| House recipe vs. your regular order | Awaiting the first blind tasting |
| 12 g vs. 24 g of sugar | [Unresolved](RESEARCH.md#the-sugar-dispute) |
| Automated tests | Check quantities, serving order and scoring. No access to the tea. |

[Run the full protocol](KARAKBENCH.md) · [Print four ballots](ballots.png) · [Report a tasting](https://github.com/HashimTheArab/chai-karak/issues/new?template=tasting.yml)

### Tools

Python 3.9+ and the standard library. The saucepan is a separate dependency.

```sh
python3 karak.py brew 2
python3 karak.py brew 4 --half-sugar --saffron
python3 karak.py panel 4 > panel.csv
# The server fills in the pick column after collecting the votes.
python3 karak.py score panel.csv
```

The calculator scales ingredients. Keep the same brewing times and check the final volume. For a crowd, start with repeated two-cup batches.
