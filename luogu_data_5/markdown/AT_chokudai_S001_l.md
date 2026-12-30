# AT_chokudai_S001_l N回スワップ

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_chokudai_S001_l

## 题目描述

给定一个数列 $a$，当你对其任意的两个元素进行了 $N$ 次交换后，如果可以将该数列变为升序排列，则输出 `YES`，否则输出 `NO`。

## 输入格式

（本题未给出具体输入格式，需要根据实际测试用例设置输入。）

## 输出格式

如果可以将数列排成升序，输出 `YES`；否则输出 `NO`。

## 样例

### 样例输入 #1

```text
5
3 1 5 4 2
```

### 样例输出 #1

```text
YES
```

### 样例输入 #2

```text
6
1 2 3 4 5 6
```

### 样例输出 #2

```text
YES
```

### 样例输入 #3

```text
7
7 6 5 4 3 2 1
```

### 样例输出 #3

```text
YES
```

### 样例输入 #4

```text
20
19 11 10 7 8 9 17 18 20 4 3 15 16 1 5 14 6 2 13 12
```

### 样例输出 #4

```text
YES
```

## 提示

### 限制条件

- $2 \leq N \leq 100,000$。

由 ChatGPT 5 翻译

## 题解（共 1 篇，已抓取 1 篇）

### 题解 1：题解 - AT2831 N回スワップ

- 作者：arkerny（UID 221987）
- 发布时间：2022-06-25 14:34
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5nwvd2fj

根据题意，可得如下结论：

- 每次将当前待交换的数交换到正确的位置时所得的交换次数最小。
- 交换总次数与最小交换次数的差大于 $0$ 且能被 $2$ 整除时可做到满足条件。

对于结论的解释：

- 将当前待交换的数交换到它本来应该在的位置时可以保证至少有一个数到达正确的位置。
- 满足最小次数交换后，设剩余数大小为 $k$ ，当且仅当 $k \bmod 2 = 0$ 时才可以满足交换（即两个数来回交换一次消耗两次交换次数）。

代码如下：

``` cpp
#include<bits/stdc++.h>
using namespace std;

typedef long long ll;
typedef unsigned long long ull;

#define il inline
#define IOS ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);

#define max(a,b) a>b?a:b
#define min(a,b) a<b?a:b

const int INF = 0x3f3f3f3f;

ll n, a[100001];

int main()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i];
    }

    ll m = n;

    for (int i = 1; i <= n; )
    {
        if (a[i] == i)
        {
            i++;
        }
        else
        {
            swap(a[i], a[a[i]]);
            m--;
        }
    }

    cout << (m >= 0 && m % 2 == 0 ? "YES" : "NO");

    return 0;
}
```

---

