# AT_keyence2020_d Swap and Flip

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_keyence2020_d

## 题目描述

有 $N$ 张卡片，编号为 $1, 2, \ldots, N$。第 $i$ 张卡片（$1 \leq i \leq N$）的一面用红色写着整数 $A_i$，另一面用蓝色写着整数 $B_i$。最开始，这些卡片按照编号顺序从左到右排成一列，且红色面朝上。

你可以重复以下操作，使得卡片正面朝上的数字序列从左到右是广义单调递增的（即对于每个 $i$（$1 \leq i \leq N-1$），第 $i+1$ 张卡片正面朝上的数字大于等于第 $i$ 张卡片正面朝上的数字）：

- 选择一个整数 $i$（$1 \leq i \leq N-1$）。交换第 $i$ 张和第 $i+1$ 张卡片的位置，并将这两张卡片都翻面。

请判断是否可以通过若干次操作使得卡片正面朝上的数字序列变为广义单调递增。如果可以，输出所需操作次数的最小值；如果不可以，输出 $-1$。

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $A_1$ $A_2$ $\ldots$ $A_N$ $B_1$ $B_2$ $\ldots$ $B_N$

## 输出格式

如果无法使序列变为单调递增，输出 $-1$。如果可以，输出所需操作次数的最小值。

## 样例

### 样例输入 #1

```text
3
3 4 3
3 2 3
```

### 样例输出 #1

```text
1
```

### 样例输入 #2

```text
2
2 1
1 2
```

### 样例输出 #2

```text
-1
```

### 样例输入 #3

```text
4
1 2 3 4
5 6 7 8
```

### 样例输出 #3

```text
0
```

### 样例输入 #4

```text
5
28 15 22 43 31
20 22 43 33 32
```

### 样例输出 #4

```text
-1
```

### 样例输入 #5

```text
5
4 46 6 38 43
33 15 18 27 37
```

### 样例输出 #5

```text
3
```

## 提示

## 限制条件

- $1 \leq N \leq 18$
- $1 \leq A_i, B_i \leq 50$（$1 \leq i \leq N$）
- 所有输入值均为整数。

## 样例解释 1

操作一次，选择 $i=1$，卡片正面朝上的数字序列变为 $[2, 3, 3]$，满足单调递增。

## 样例解释 2

无论进行多少次操作，卡片正面朝上的数字序列都为 $[2, 1]$，无法变为单调递增。

## 样例解释 3

有时不需要进行任何操作。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：AT_keyence2020_d

- 作者：cosf（UID 516725）
- 发布时间：2024-06-04 20:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/orfddlwn

观察一下性质。可以发现，第 $i$ 张卡片如果最后朝上的是 $B$ 面，则它所在位置的奇偶性必然和原先不同。

因此，我们枚举哪些牌最后是 $B$ 面朝上的（必定有偶数张），所以，我们希望能算出最后第 $i$ 张牌的位置 $p_i$，然后模拟冒泡即可算出所需的步数。

怎么算 $p_i$ 呢？可以通过两次排序算出。首先，若某两张牌朝上的数字不同，则小的一定在前。否则，要分奇偶性。

考虑一堆朝上数字一样的数，先判断最后他们位置中奇偶性是否能对上，然后对于同一种奇偶性的，按照开始的位置排即可。

时间复杂度 $O(2^nn^2)$。具体实现见代码。

```cpp
#include <algorithm>
#include <iostream>
#include <queue>
using namespace std;

#define MAXN 25
#define INF 0x3ffff3ff
#define popcount __builtin_popcount

int n;

int a[MAXN][2];
int p[MAXN];

int main()
{
    cin >> n;
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i][i & 1]; // 这样分奇偶性更方便
        p[i] = i;
    }
    for (int i = 1; i <= n; i++)
    {
        cin >> a[i][(i ^ 1) & 1];
    }
    int res = INF;
    for (int s = 0; s < (1 << n); s++)
    {
        if (popcount(s) & 1)
        {
            continue;
        }
        sort(p + 1, p + n + 1, [s](int x, int y) { // 第一次排序
            int vx = a[x][(x ^ (s >> (x - 1))) & 1];
            int vy = a[y][(y ^ (s >> (y - 1))) & 1];
            if (vx != vy)
            {
                return vx < vy;
            }
            else
                {
                return x < y;
            }
        });
        int l = 1;
        bool ok = true;
        for (int r = 1; r <= n; r = l)
        {
            int c[2] = {}, d[2] = {};
            while (l <= n && a[p[l]][(p[l] ^ (s >> (p[l] - 1))) & 1] == a[p[r]][(p[r] ^ (s >> (p[r] - 1))) & 1])
            {
                c[(p[l] ^ (s >> (p[l] - 1))) & 1]++;
                d[l & 1]++;
                l++;
            }
            if (c[0] != d[0] || c[1] != d[1]) // 判断奇偶性的数量是否对上
                {
                ok = false;
                break;
            }
            queue<int> q[2] = {queue<int>(), queue<int>()};
            for (int i = r; i < l; i++)
            {
                q[(p[i] ^ (s >> (p[i] - 1))) & 1].push(p[i]);
            }
            for (int i = r; i < l; i++) // 二次排序
            {
                p[i] = q[i & 1].front();
                q[i & 1].pop();
            }
        }
        if (ok)
        {
            int cr = 0; // 模拟冒泡
            for (int i = n; i > 1; i--)
            {
                for (int j = 1; j < i; j++)
                {
                    if (p[j] == i)
                    {
                        cr++;
                        swap(p[j], p[j + 1]);
                    }
                }
            }
            res = min(res, cr);
        }
    }
    if (res != INF)
    {
        cout << res << endl;
    }
    else
        {
        cout << -1 << endl;
    }
    return 0;
}

```

---

### 题解 2：Swap and Flip

- 作者：#SUSPENDED#（UID 490461）
- 发布时间：2022-02-20 16:30
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/irpal2hc

### 题意

一张牌有正反两面，都有数字，有操作交换相邻两张卡牌，交换的时候两张牌都会翻转，问最少操作次数使得卡牌满足数字非降，$n \le 18$
### 分析

 $n \le 18$ 明示状压，首先要看什么样的序列是合法的
我们以 0 1 表示卡牌相对于初始状态是否翻转

1.1的数量为偶数，自己模拟一下就懂了  
2.卡牌移动的距离和卡牌在那个位置上的正反是有关系的，奇数距离肯定是反面，偶数是正面

我们可以暴力枚举每张卡牌的 01 状态,一共   $2^n$ 种状态，然后以以上条件判断合法后进行匹配，显然原序列每张牌和最左边一张可以匹配上的牌匹配是最优的，得出卡牌交换后每个序号所在的位置后，逆序数就是最小交换次数
复杂度 $O(2^n*n^2)$ 
```cpp
#include<bits/stdc++.h>
using namespace std;
#define pb push_back
#define F first
#define S second
#define mkp make_pair
#define pii pair<int,int>
typedef long long ll;
const int inf=0x3f3f3f3f;
const int maxn=2e5+5;
pair<int,int>pre[maxn],after[maxn];
int n;
int vis[maxn],a[maxn],b[maxn],p[maxn];
int solve(int s){
	int cnt=0;
	for(int i=0;i<n;i++)vis[i]=0;
	for(int i=0;i<n;i++){
		if((s>>i)&(1)){
			cnt++;
			pre[i]=mkp(b[i],1);
			after[i]=pre[i];
		}
		else {
			pre[i]=mkp(a[i],0);
			after[i]=pre[i];
		}
	}
	if(cnt&1)return inf;
	cnt=0;
	sort(after,after+n);
	for(int i=0;i<n;i++){
		for(int j=0;j<n;j++){
			if(after[j].first==pre[i].first&&((abs(i-j)%2)==pre[i].second)&&vis[j]==0){
				vis[j]=1,cnt++,p[i]=j;
				break;
			}
		}
	}
	if(cnt!=n)return inf;
	int ans=0;
	for(int i=0;i<n;i++){
		for(int j=i+1;j<n;j++){
			if(p[j]<p[i])ans++;
		}
	}

	return ans;
}
int main(){
	scanf("%d",&n);
	for(int i=0;i<n;i++)scanf("%d",&a[i]);
	for(int i=0;i<n;i++)scanf("%d",&b[i]);
	int ans=inf;
	for(int i=0;i<1<<n;i++){
		ans=min(ans,solve(i));
	}
	printf("%d\n",ans==inf?-1:ans);
}

---

