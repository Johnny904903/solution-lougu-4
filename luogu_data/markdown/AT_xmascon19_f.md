# AT_xmascon19_f Stamps 1

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 枚举
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_xmascon19_f

## 题目描述

兔子有一个 $H \times W$ 的矩形格子。格子的第 $i$ 行（$1 \leq i \leq H$）、第 $j$ 列（$1 \leq j \leq W$）的格子称为格子 $(i, j)$。

格子 $(i, j)$ 的初始状态由字符 $S_{i,j}$ 表示，`#` 表示已经被涂黑，`.` 表示尚未被涂黑。

兔子收到了一个圣诞礼物——一个印章。

每次使用这个印章，可以将一个高 $H/2$、宽 $W/2$ 的矩形区域全部涂黑。也就是说，选择整数 $i_0, j_0$ 后，可以将所有满足 $i_0 \leq i < i_0 + H/2$ 且 $j_0 \leq j < j_0 + W/2$ 的格子 $(i, j)$ 全部涂黑。

兔子想用这个印章将所有格子都涂黑。请问最少需要盖几次印章？

## 输入格式

输入以如下格式从标准输入读入。

> $H$ $W$  
> $S_{1,1} S_{1,2} \ldots S_{1,W}$  
> $S_{2,1} S_{2,2} \ldots S_{2,W}$  
> $\vdots$  
> $S_{H,1} S_{H,2} \ldots S_{H,W}$

## 输出格式

输出使所有格子都被涂黑所需的最小印章次数。

## 样例

### 样例输入 #1

```text
4 4
#..#
#.#.
..##
..##
```

### 样例输出 #1

```text
3
```

### 样例输入 #2

```text
2 6
######
######
```

### 样例输出 #2

```text
0
```

## 提示

### 限制条件

- $2 \leq H, W \leq 1000$
- $H, W$ 均为偶数
- $S_{i,j}$ 仅为 `.` 或 `#`

### 样例解释 1

例如，如下图所示的盖章方式，可以在 $3$ 次内将所有格子涂黑。  
![](https://img.atcoder.jp/xmascon19/b50ca03a62fb58d6362e2ea94e6d1e7d.png)

由 ChatGPT 4.1 翻译

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：题解：AT_xmascon19_f Stamps 1

- 作者：Algorithm_Ghost（UID 2248276）
- 发布时间：2026-09-05 15:39
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/vu86ps6f

本题不仅可以用数学思路，还可以用暴力思路。

我们可以运用`DFS`，因为最多只用盖 $4$ 次章，所以我们可以用`DFS`搜索每一个可以盖章的点位，因为我们想要章数尽可能小，所以我们让他尽量任意两个章不互相覆盖。然后去枚举。
在上面这个条件下，最多枚举 $4\times(W/2)\times(H/2)$ 次，所以完全没有超时的风险。

---

### 题解 2：题解：AT_xmascon19_f Stamps 1

- 作者：Algorithm_Ghost（UID 2248276）
- 发布时间：2026-08-27 17:41
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/65ossgyt

# 1.思路
这是一个经典的位掩码枚举问题。由于印章的大小固定了，
长为 $H/2$，宽为 $W/2$，且只能放置在四个特定的位置（左上、右上、左下、右下）才能有效覆盖网格的不同部分而不超出边界（或者说，超出边界的放置通常不如这四个标准位置优，因为题目隐含了印章必须完全在网格内或至少覆盖有效区域，而实际上只有这 $4$ 种“对齐”的放置方式能最有效地划分区域）。

# 2.方法
所以我们只要分 $4$ 种情况去考虑，也就是将整个大矩形分成 $4$ 个部分：

1. $(0,0)$ 覆盖第 $2$ 象限；
2. $(0,w/2)$ 覆盖第 $1$ 象限；
3. $(H/2,0)$ 覆盖第 $3$ 象限；
4. $(H/2,W/2)$ 覆盖第 $4$ 象限；

我们只需要遍历每一个白色格子，然后判断在哪个象限就行了。
# 3.代码实现
```cpp
#include<bits/stdc++.h>
using namespace std;

int main() {
    int H,W, ans = 0;
    cin >>H>>W;
    vector<string> s(H);
    for (int i = 0; i < H; ++i) cin >> s[i];
    int h = H / 2;
    int w = W / 2;
    bool need[4] = {false, false, false, false};
    for (int i = 0; i < H; ++i) {
        for (int j = 0; j < W; ++j) {
            if (S[i][j] == '.') {
                if (i < h && j < w) need[0] = true; 
                else if (i < h && j >= w) need[1] = true; 
                else if (i >= h && j < w) need[2] = true; 
                else if (i >= h && j >= w) need[3] = true; 
            }
        }
    }
    for (int k = 0; k < 4; ++k)if (need[k] )ans++;
    cout << ans <<endl;
}

```
这就是所有代码了。

各位 dalao 请点赞，别逼我求你，QAQ~~

---

### 题解 3：题解：AT_xmascon19_f Stamps 1

- 作者：cly378（UID 2112564）
- 发布时间：2026-10-21 19:35
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3d80lrhw

## 题意

 这道题给定一个 $H \times W$ 的偶数边长网格，部分网格已经被涂黑，我们每次可以放置一个尺寸为 $(\frac{H}{2}) \times (\frac{W}{2})  $ 的印章，将印章覆盖的整片矩形区域全部涂黑，目的是用最少的盖章次数，把整个网格的所有格子都涂成全黑。

## 解题思路

先统计当前掩码选中的印章总数。

如果当前选中的印章数已经大于我们当前记录的最小答案，可以直接跳过。

遍历所有预先收集好的空白格子，判断每个空白格子是否至少都被当前选中的随便一个印章覆盖。

如果所有空白格子都能被覆盖，就用当前的印章次数更新全局的最小答案。

---

### 题解 4：题解：AT_xmascon19_f Stamps 1

- 作者：weilycoder（UID 818693）
- 发布时间：2025-12-31 22:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/it57o9rg

审题解的时候刷到的。

原题 clist 上标的 2425，但我感觉比较典，因此先评绿。

根据我的个人做法，上了贪心和枚举的 tag。

---

首先发现只要在四个角上分别盖一次印章，一定可以满足要求，因此只需要判断答案是 $0,1,2,3,4$ 中的哪一个即可。

先取出所有需要被覆盖的点的坐标。

---

## Case 0

若不存在需要被覆盖的点，则答案为 $0$。

---

## Case 1

判断是否可以只使用 $1$ 个印章解决问题。

选取一个最小的覆盖所有点的矩形，检查印章的长宽是否分别大于矩形的长宽即可。

---

## Case 2

判断是否可以使用 $2$ 个以内的印章解决问题。

还是选出最小的覆盖所有点的矩形，通过一些繁琐但不难的分讨可以得到选择的 $2$ 个印章一定在矩形的两个对角上。

总共有两种情况，对于每种情况，处理两个矩形的范围，然后对于每个点，检查是否在这两个矩形的范围内。

两种情况有一种成立时，可以使用 $2$ 个印章解决问题。

---

## Case 3

判断是否可以使用 $3$ 个以内的印章解决问题。

做一些繁琐的分讨后发现一定有一个印章是在矩形的一个角上的。

因此先枚举哪个角上有一个印章。

然后把被这个印章覆盖的点去掉，对于剩下的点，检查是否可以使用 $2$ 个印章解决问题。

---

## Case 4

若不能使用 $3$ 个印章解决问题，则必须使用 $4$ 个印章。

---

:::info[Code]
```cpp
#include <bits/stdc++.h>
using namespace std;

static size_t sub_max0(size_t x, size_t y) { return x > y ? x - y : 0; }

struct Area {
  size_t top, bottom, left, right;

  Area(size_t top, size_t bottom, size_t left, size_t right)
      : top(top), bottom(bottom), left(left), right(right) {}

  bool operator()(size_t x, size_t y) const {
    return top <= x && x < bottom && left <= y && y < right;
  }

  size_t height() const { return bottom - top; }
  size_t width() const { return right - left; }

  static Area from_top_left(size_t top, size_t left, size_t n, size_t m) {
    return Area(top, top + n, left, left + m);
  }

  static Area from_top_right(size_t top, size_t right, size_t n, size_t m) {
    return Area(top, top + n, sub_max0(right, m), right);
  }

  static Area from_bottom_left(size_t bottom, size_t left, size_t n, size_t m) {
    return Area(sub_max0(bottom, n), bottom, left, left + m);
  }

  static Area from_bottom_right(size_t bottom, size_t right, size_t n,
                                size_t m) {
    return Area(sub_max0(bottom, n), bottom, sub_max0(right, m), right);
  }

  static Area from_points(const vector<pair<size_t, size_t>> &points) {
    if (points.empty())
      return Area(0, 0, 0, 0);
    size_t top = points[0].first, bottom = points[0].first + 1;
    size_t left = points[0].second, right = points[0].second + 1;
    for (const auto &[x, y] : points) {
      top = min(top, x), bottom = max(bottom, x + 1);
      left = min(left, y), right = max(right, y + 1);
    }
    return Area(top, bottom, left, right);
  }
};

int main() {
  cin.tie(nullptr)->sync_with_stdio(false);
  cin.exceptions(cin.failbit | cin.badbit);

  size_t n, m;
  cin >> n >> m;
  size_t x = n >> 1, y = m >> 1;

  vector<string> maze(n);
  for (auto &row : maze)
    cin >> row, row.resize(m);

  auto check0 = [](const vector<pair<size_t, size_t>> &points) {
    return points.empty();
  };

  auto check1 = [x, y](const vector<pair<size_t, size_t>> &points) -> bool {
    Area area = Area::from_points(points);
    return area.height() <= x && area.width() <= y;
  };

  auto check2 = [x, y](const vector<pair<size_t, size_t>> &points) {
    Area area = Area::from_points(points);

    Area a0 = Area::from_top_left(area.top, area.left, x, y);
    Area a1 = Area::from_top_right(area.top, area.right, x, y);
    Area a2 = Area::from_bottom_left(area.bottom, area.left, x, y);
    Area a3 = Area::from_bottom_right(area.bottom, area.right, x, y);

    return all_of(points.begin(), points.end(),
                  [&](const pair<size_t, size_t> &p) {
                    return a0(p.first, p.second) || a3(p.first, p.second);
                  }) ||
           all_of(points.begin(), points.end(),
                  [&](const pair<size_t, size_t> &p) {
                    return a1(p.first, p.second) || a2(p.first, p.second);
                  });
  };

  auto check3 = [x, y, &check2](const vector<pair<size_t, size_t>> &points) {
    Area area = Area::from_points(points);

    Area a0 = Area::from_top_left(area.top, area.left, x, y);
    Area a1 = Area::from_top_right(area.top, area.right, x, y);
    Area a2 = Area::from_bottom_left(area.bottom, area.left, x, y);
    Area a3 = Area::from_bottom_right(area.bottom, area.right, x, y);

    auto filter_out_area = [](const Area &a,
                              const vector<pair<size_t, size_t>> &points) {
      vector<pair<size_t, size_t>> filtered;
      for (const auto &[i, j] : points)
        if (!a(i, j))
          filtered.emplace_back(i, j);
      return filtered;
    };
    return check2(filter_out_area(a0, points)) ||
           check2(filter_out_area(a1, points)) ||
           check2(filter_out_area(a2, points)) ||
           check2(filter_out_area(a3, points));
  };

  vector<pair<size_t, size_t>> points;
  for (size_t i = 0; i < n; ++i)
    for (size_t j = 0; j < m; ++j)
      if (maze[i][j] == '.')
        points.emplace_back(i, j);

  if (check0(points))
    cout << "0\n";
  else if (check1(points))
    cout << "1\n";
  else if (check2(points))
    cout << "2\n";
  else if (check3(points))
    cout << "3\n";
  else
    cout << "4\n";

  return 0;
}
```
:::

代码有 Copilot 成分。

---

