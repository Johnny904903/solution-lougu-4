# AT_abc197_e [ABC197E] Traveler

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc197_e

## 题目描述

在数轴上有 $N$ 个球，从球 $1$ 到球 $N$。  
球 $i$ 位于坐标 $X_i$。  
每个球都有一个用 $1$ 到 $N$ 之间的整数表示的颜色，球 $i$ 的颜色用整数 $C_i$ 表示。  
现在你位于坐标 $0$，你可以以每秒 $1$ 的速度在数轴上移动，要求你收集所有的球并回到坐标 $0$。  
在这个过程中，将球的颜色按照收集顺序排列时，必须是广义单调递增的。  
要收集一个球，你必须到达与球相同的坐标，但你可以选择在能够收集球的时候不收集它。  
请你求出，从坐标 $0$ 出发，收集所有球并回到坐标 $0$ 所需的最小时间。

## 输入格式

输入以如下格式从标准输入读入。

> $N$  
> $X_1$ $C_1$  
> $X_2$ $C_2$  
> $X_3$ $C_3$  
> $\vdots$  
> $X_N$ $C_N$

## 输出格式

输出答案（单位为秒）。

## 样例

### 样例输入 #1

```text
5
2 2
3 1
1 3
4 2
5 3
```

### 样例输出 #1

```text
12
```

### 样例输入 #2

```text
9
5 5
-4 4
4 3
6 3
-5 5
-3 2
2 2
3 3
1 4
```

### 样例输出 #2

```text
38
```

## 提示

### 限制条件

- $1 \leq N \leq 2 \times 10^5$
- $|X_i| \leq 10^9$
- $X_i \neq X_j\ (i \neq j)$
- $X_i \neq 0$
- $1 \leq C_i \leq N$
- 输入中的所有值均为整数

### 样例解释 1

最优的行动方式如下：  
- 用 $3$ 秒移动到坐标 $3$，收集球 $2$  
- 用 $1$ 秒移动到坐标 $2$，收集球 $1$  
- 用 $2$ 秒移动到坐标 $4$，收集球 $4$  
- 用 $1$ 秒移动到坐标 $5$，收集球 $5$  
- 用 $4$ 秒移动到坐标 $1$，收集球 $3$  
- 用 $1$ 秒回到坐标 $0$  
将球的颜色按照收集顺序排列为 $1, 2, 2, 3, 3$，是广义单调递增的。

由 ChatGPT 4.1 翻译

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Self_Silent（UID 1248987）
- 发布时间：2026-05-06 12:02
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/2o77oa3d

### 题解：AT_abc197_e [ABC197E] Traveler

#### 题意
从原点 $0$ 出发，收集所有球，要求收集的球颜色序列**非降**，最后返回原点。球的位置互不相同且不为 $0$。

#### 思路
- 按颜色对球分组，同色的球可以在一次行进中收集完毕。
- 收集完一种颜色的所有球后，你必然停在该颜色的**最左端**或**最右端**位置。
- 按颜色值从小到大进行动态规划。

#### DP 状态定义
设：
- $L_c$：颜色 $c$ 的最左端位置。
- $R_c$：颜色 $c$ 的最右端位置。
- $\text{len}_c = R_c - L_c$：颜色 $c$ 的区间长度。

定义：
- $\text{dp}_L[c]$：收集完颜色 $c$ 及之前的所有球，且**停在 $L_c$** 的最小时间。
- $\text{dp}_R[c]$：收集完颜色 $c$ 及之前的所有球，且**停在 $R_c$** 的最小时间。

初始状态（虚拟颜色 $0$ 在原点）：
$$
L_0 = R_0 = 0,\quad \text{dp}_L[0] = \text{dp}_R[0] = 0
$$

#### 转移方程
设 $p$ 为上一颜色，$c$ 为当前颜色。

- 若当前停在 $L_c$，则最后一段路程是从上一颜色的某个端点移动到 $R_c$（因为要先走到另一端才能收集完整个区间），然后走过整个区间长度 $\text{len}_c$：

$$
\text{dp}_L[c] = \min\Big(\text{dp}_L[p] + |L_p - R_c|,\; \text{dp}_R[p] + |R_p - R_c|\Big) + \text{len}_c
$$

- 若当前停在 $R_c$，则最后一段路程是从上一颜色的某个端点移动到 $L_c$，再走过整个区间长度：

$$
\text{dp}_R[c] = \min\Big(\text{dp}_L[p] + |L_p - L_c|,\; \text{dp}_R[p] + |R_p - L_c|\Big) + \text{len}_c
$$

#### 答案
设 $\text{last}$ 为实际出现的最大颜色值。最终需要从最后一个颜色的端点返回原点：

$$
\text{ans} = \min\Big(\text{dp}_L[\text{last}] + |L_{\text{last}}|,\; \text{dp}_R[\text{last}] + |R_{\text{last}}|\Big)
$$

---

### 题解 2：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Lpr110（UID 1321490）
- 发布时间：2026-05-06 14:58
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/40aa431q

# 题解：AT_abc197_e [ABC197E] Traveler

## 题意简述
数轴上有 $n$ 个球，每个球的坐标为 $x_i$，颜色为 $c_i$。从坐标 $0$ 出发，按颜色编号非降序收集所有球，最终返回坐标 $0$，求最短移动距离。

## 题目分析
本题的核心是对同颜色球的区间压缩与动态规划优化：
1.  **区间压缩**：同一种颜色的球分布在数轴上的一段区间内，收集该颜色的所有球等价于走完该区间的两个端点，因此只需记录每种颜色的最左、最右端点。
2.  **动态规划建模**：定义两种状态，覆盖处理完一种颜色后停在区间左端点或右端点的情况，通过状态转移计算全局最优解。
3.  **状态转移**：处理当前颜色时，必须走完该颜色的区间，再根据上一状态的位置，计算从上个区间端点到当前区间端点的移动距离，更新状态值。

---

## 解题思路与状态设计

### 状态定义
- 设 $a_i$ 为颜色 $i$ 所有球的最小坐标（区间左端点）。
- 设 $b_i$ 为颜色 $i$ 所有球的最大坐标（区间右端点）。
- 设 $len_i = b_i - a_i$ 为颜色 $i$ 区间的固定长度，收集该颜色必须走完这段距离。
- $dp_{i,0}$：处理完颜色 $i$ 的所有球，停在左端点 $a_i$ 时的最小总路程。
- $dp_{i,1}$：处理完颜色 $i$ 的所有球，停在右端点 $b_i$ 时的最小总路程。

### 初始化
对于第一个有球的颜色 $c$：
- 停在左端点 $a_c$：需先从原点走到右端点，再横穿区间到左端点，路程为：
  $$dp_{c,0} = |b_c| + len_c$$
- 停在右端点 $b_c$：需先从原点走到左端点，再横穿区间到右端点，路程为：
  $$dp_{c,1} = |a_c| + len_c$$

### 状态转移
设上一个有球的颜色为 $last$，当前处理颜色为 $i$：
1.  转移到 $dp_{i,0}$（停在当前区间左端点 $a_i$）
    最优路径为：先走到当前区间右端点 $b_i$，再向左走完区间到 $a_i$。
    从上个状态到 $b_i$ 有两种可能：
    - 上一轮停在 $last$ 的右端点：路程为 $dp_{last,1} + |b_{last} - b_i|$
    - 上一轮停在 $last$ 的左端点：路程为 $dp_{last,0} + |a_{last} - b_i|$
    取两者的最小值，再加上当前区间长度：
    $$dp_{i,0} = \min\left(dp_{last,1} + |b_{last} - b_i|,\ dp_{last,0} + |a_{last} - b_i|\right) + len_i$$

2.  转移到 $dp_{i,1}$（停在当前区间右端点 $b_i$）
    最优路径为：先走到当前区间左端点 $a_i$，再向右走完区间到 $b_i$。
    从上个状态到 $a_i$ 有两种可能：
    - 上一轮停在 $last$ 的右端点：路程为 $dp_{last,1} + |b_{last} - a_i|$
    - 上一轮停在 $last$ 的左端点：路程为 $dp_{last,0} + |a_{last} - a_i|$
    取两者的最小值，再加上当前区间长度：
    $$dp_{i,1} = \min\left(dp_{last,1} + |b_{last} - a_i|,\ dp_{last,0} + |a_{last} - a_i|\right) + len_i$$

### 最终答案
处理完所有颜色后，从最后一种颜色的区间端点返回原点，取两种情况的最小值：
$$ans = \min\left(dp_{last,0} + |a_{last}|,\ dp_{last,1} + |b_{last}|\right)$$

---

### 题解 3：题解：AT_abc197_e [ABC197E] Traveler

- 作者：ycy1124（UID 1199534）
- 发布时间：2025-03-08 17:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5b7j4m80

### 题意
题意很简单，这里不多讲。
### 思路
发现这是一道很裸的 dp 题。我们发现，每次取某个编号的所有点的策略一定是从当前点这些点中最左或最右的任意一个然后在走到另一个。至于为什么要这样做，我们考虑往左走到一半往右走，由于还是要回来取最左边的点的，所以会导致回头的这一段比上述方案至少多走一次，肯定是不优的。于是我们可以设 $dp_{i,0/1}$ 表示走到所有编号为 $i$ 的点后停在最左边的点和最右边的点所需的最小时间。每次只需要从上次的两端转移即可。具体转移方程见代码，需要注意的是最后要回到 $0$。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,dp[200005][2],l[200005],r[200005],las;
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		l[i]=1e18;
		r[i]=-1e18;
	}
	for(int i=1;i<=n;i++){
		int x,c;
		cin>>x>>c;
		l[c]=min(l[c],x);
		r[c]=max(r[c],x);
	}
	for(int i=1;i<=n;i++){
		if(l[i]==1e18||r[i]==-1e18){
			continue;
		}
		dp[i][0]=min(dp[las][1]+abs(r[i]-l[i])+abs(r[las]-r[i]),dp[las][0]+abs(l[las]-r[i])+abs(r[i]-l[i]));
		dp[i][1]=min(dp[las][1]+abs(l[i]-r[i])+abs(l[i]-r[las]),dp[las][0]+abs(l[i]-r[i])+abs(l[i]-l[las]));//最终要走到右端，所以肯定先从上一个位置走到左端，再走到右端。最终走到左端同理。
		las=i;//记录上一个编号
	} 
	cout<<min(dp[las][0]+abs(l[las]),dp[las][1]+abs(r[las]));
	return 0;
}
```
[AC 记录](https://www.luogu.com.cn/record/206680606)。

---

### 题解 4：题解：AT_abc197_e [ABC197E] Traveler

- 作者：dangerous_tDp（UID 800482）
- 发布时间：2025-05-10 22:05
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8imawp8f

$upd.2025.10.2$ 改善了码风。

### 分析
#### 题意
在一条数轴上有 $n$ 个节点，按优先级分为一些区间，需求出从原点出发按优先级轮流经过每段区间后回到原点的最短距离。
#### 前置结论
当下一步要走的区间包含上一步终点时，最优策略必然为先左后右或先右后左。
#### 证明（其实是口胡出来的）
设上一步终点为 $x$，当前经过的区间中节点按升序在点 $x$ 两侧分别为 $a_l$ 至 $a_m$ 和 $a_{m + 1}$ 至 $a_r$。则大致有三种策略:  
- 从点 $x$ 走至点 $a_l$ 后再到点 $a_r$，总路程为：

$$(x - a_l) + (a_r - a_l) = x + a_r - 2 \times a_l$$

- 从点 $x$ 走至点 $a_r$ 后再到点 $a_l$，总路程为：

$$(a_r - x) + (a_r - a_l) = 2 \times a_r - x - a_l$$

- 从点 $x$ 开始，在点 $x$ 两边反复横跳，总路程为：

$$(x - a_m) + (a_{m + 1} - a_m) + (a_{m + 1} - a_{m - 1}) + (a_{m + 2} - a_{m - 1}) + ... + (a_{r - 1} - a_l) + (a_r - a_l)$$

易得，前两种策略最优。
### 解题思路
由题意得：
- 每段区间的最小路程必然是总最小路程的一部分，满足最优子结构性质。
- 每段区间的终点都是下一段区间新的起点，求当前区间的最短路程不需要知道之前的起点和路径，满足无后效性。

——所以，我们可以通过动态规划求解！

设 $f_{i, 0}$ 表示前 $i - 1$ 段区间中终点为区间左端点时的最短路径 $f_{i, 1}$ 表示前 $i - 1$ 段区间中终点为区间右端点时的最短路径 $nowl_i$ 和 $nowr_i$ 分别表示第 $i$ 段区间中节点的左右端点。

思考一下可以得到转移：

- $$f_{i, 0} = \min(f_{i - 1, 0} + \left|nowl_{i - 1} - nowr_i\right| + \left|nowl_i - nowr_i\right|, f_{i - 1, 1} + \left|nowr_i - nowr_{i - 1}\right| + \left|nowl_i - nowr_i\right|)$$
- $$f_{i, 1} = \min(f_{i - 1, 0} + \left|nowl_{i - 1} - nowl_i\right| + \left|nowl_i - nowr_i\right|, f_{i - 1, 1} + \left|nowl_i - nowr_{i - 1}\right| + \left|nowl_i - nowr_i\right|)$$

### 代码

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n, sum, f[200010][3];
vector<int> now[200010];
pair<int, int> a[200010];
signed main(){
	cin >> n;
	for (int i = 1; i <= n; i ++)
        cin >> a[i].second >> a[i].first;
	sort(a + 1, a + n + 1);//按优先级排序
	for (int i = 1; i <= n; i ++)
        sum += (a[i].first != a[i - 1].first), now[sum].push_back(a[i].second);//按优先级划分区间
	f[0][1] = f[0][0] = 0, now[0].push_back(0);//初始化，从原点出发
	for (int i = 1; i <= sum; i ++){
		sort(now[i].begin(), now[i].end());//区间内节点升序排序
        int minn1 = f[i - 1][0] + abs(now[i - 1][0] - now[i][now[i].size() - 1]);
        minn1 += abs(now[i][0] - now[i][now[i].size() - 1]);
        int minn2 = f[i - 1][1] + abs(now[i][now[i].size() - 1] - now[i - 1][now[i - 1].size() - 1]);
        minn2 += abs(now[i][0] - now[i][now[i].size() - 1]);
        int minn3 = f[i - 1][0] + abs(now[i - 1][0] - now[i][0]);
        minn3 += abs(now[i][0] - now[i][now[i].size() - 1]);
        int minn4 = f[i - 1][1] + abs(now[i][0] - now[i - 1][now[i - 1].size() - 1]);
        minn4 += abs(now[i][0] - now[i][now[i].size() - 1]);
		f[i][0] = min(minn1, minn2);
        f[i][1] = min(minn3, minn4);
        //转移如上
	}
	cout << min(f[sum][0] + abs(now[sum][0]), f[sum][1] + abs(now[sum][now[sum].size() - 1]));
    //别忘了回到原点
	return 0;
}
```
完结撒花（如有错误还请不吝指出）！

---

### 题解 5：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Lcm_simida（UID 1077535）
- 发布时间：2025-01-21 21:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/acfwmlnv

## [题目传送门](https://www.luogu.com.cn/problem/AT_abc197_e)

很明显，只要经过同一编号最左的点和最右的点即可经过此编号的所有点，无需证明。由此我们可以将题目转换成有 $m$ 个区间，需要依次经过每个区间，求出最小的时间代价。

求出 $m$ 个区间的左右端点，再线性动规即可。

每次只需取上个编号的左端点和右端点转移过来的最小值即可。
## AC Code：

```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,num=0,dp[200005][2];//0:左，1：右 
struct node{
	long long l,r;
}a[200005],c[200005];
bool cmp(node x,node y){
	return x.r<y.r||(x.r==y.r&&x.l<y.l);
}
int main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;
	for(long long i=1;i<=n;i++) cin>>c[i].l>>c[i].r;
	sort(c+1,c+n+1,cmp);
	for(long long i=1;i<=n;i++){
		if(c[i].r!=c[i-1].r){a[++num].l=c[i].l;a[num].r=c[i].l;}
		a[num].r=max(a[num].r,c[i].l);
	}
	dp[1][0]=abs(a[1].r)+abs(a[1].r-a[1].l);
	dp[1][1]=abs(a[1].l)+abs(a[1].l-a[1].r);
	for(long long i=2;i<=num;i++){
		dp[i][0]=min(dp[i-1][0]+abs(a[i-1].l-a[i].r)+abs(a[i].r-a[i].l),dp[i-1][1]+abs(a[i-1].r-a[i].r)+abs(a[i].r-a[i].l));
		dp[i][1]=min(dp[i-1][0]+abs(a[i-1].l-a[i].l)+abs(a[i].l-a[i].r),dp[i-1][1]+abs(a[i-1].r-a[i].l)+abs(a[i].l-a[i].r));
	}
	cout<<min(dp[num][0]+abs(a[num].l),dp[num][1]+abs(a[num].r));
	return 0;
}
```

---

### 题解 6：题解：AT_abc197_e [ABC197E] Traveler

- 作者：ForgetOIDuck（UID 464712）
- 发布时间：2024-07-08 08:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a705momw

### 思路
看到选的颜色单调不减，考虑 dp，设 $dp_i$ 表示选完颜色 $i$ 后的最小距离。

接下来我们需要确定选择这些颜色为 $i$ 的球的顺序。

容易发现开始选球时一定是先到最左边再一直向右，或先到最右边再一直向左。这两种选法是最优的。

于是我们输入时记录每种颜色球的最小和最大坐标，分别为 $l_i$ 和 $r_i$。

为了确定起点，我们给 $dp$ 数组再加一维 $0/1$，表示上一轮的终点是左 $/$ 右端点。

对此我们可以写出转移方程：
$$
dp_{i,0}=\min\{dp_{i-1,0}+|l_{i-1}-r_i|,
dp_{i-1,1}+|r_{i-1}-l_i|\}+|l_i-r_i|,\\dp_{i,1}=\min\{dp_{i-1,0}+|l_{i-1}-l_i|,
dp_{i-1,1}+|r_{i-1}-r_i|\}+|l_i-r_i|.
$$

注意点：

- 可能有没有球的颜色。
- 起点是 $0$。
- 最后要回到 $0$。

时间复杂度 $O(n)$。

### AC 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll n, dp[200002][2], minn[200002], maxn[200002];
bool f[200002];
int main() {
	cin >> n;
	for (ll i = 1; i <= n; i ++ ) minn[i] = 0x3f3f3f3f, maxn[i] = -0x3f3f3f3f;
	for (ll i = 1, x, y; i <= n; i ++ ) cin >> y >> x, minn[x] = min(minn[x], y), maxn[x] = max(maxn[x], y), f[x] = 1;
	ll t = 1;
	while (! f[t]) t ++;
	dp[t][0] = abs(maxn[t]) + abs(minn[t] - maxn[t]), dp[t][1] = abs(minn[t]) + abs(minn[t] - maxn[t]);
	for (ll i = t + 1; i <= n; i ++ ) if (f[i])
		dp[i][0] = min(dp[t][0] + abs(minn[t] - maxn[i]), dp[t][1] + abs(maxn[t] - maxn[i])) + abs(minn[i] - maxn[i]),
		dp[i][1] = min(dp[t][0] + abs(minn[t] - minn[i]), dp[t][1] + abs(maxn[t] - minn[i])) + abs(minn[i] - maxn[i]),
		t = i;
	cout << min(dp[t][0] + abs(minn[t]), dp[t][1] + abs(maxn[t]));
}
```

---

### 题解 7：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Charles_with_wkc（UID 1015002）
- 发布时间：2024-10-18 23:38
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8owdf5ab

# 思路：
**线性 dp**。 
# 线性DP：
$l$ 指代上一次的 $L$。  
$r$ 指代上一次的 $R$。  
$L$ 指本次的 $L$。  
$R$ 指本次的 $R$。  
$last$ 上一次存在是多少。  
$r_n$ 是相同的值的坐标最大的。   
$r_1$ 是相同的值的坐标最小的。   
$dp_{c,0}$ 是算到第 $c$ 中时停留在左边。   
$dp_{c,1}$ 是算到第 $c$ 中时停留在右边。   
$dp_{c,0}=\min \begin{cases} 
dp_{last,0}+ | r_n-l | +r_n-r_1 \\
					dp_{last,1}+ | r_n-r | +r_n-r_1\\
				\end{cases}$    
从上一次的 $l$ 走到这次的 $R$ 在走到本次的 $L$ 和从上一次的 $r$ 走到这次的 $R$ 再走到本次的 $L$ 这两种情况去最小。     
$dp_{c,1}=\min \begin{cases}
				dp_{last,0}+ | r_1-l | +r_n-r_1\\
				dp_{last,1}+ | r_1-r | +r_1-r_1\\
				\end{cases}$  
从上一次的 $l$ 走到这次的 $L$ 在走到本次的 $R$ 和从上一次的 $r$ 走到这次的 $L$ 再走到本次的 $R$ 这两种情况去最小。  
# 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=2e5+5;
int n,l,r,last,x,y;
vector<int>v[N];
int dp[N][2];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>x>>y;//x:位置 y:值 
		v[y].push_back(x);//分类 
	}
	for(int c=1;c<=n;c++){//题目中说明了不会超过 n
		if(v[c].size()==0) continue;//不存在
		sort(v[c].begin(),v[c].end());//位置排序
		dp[c][0]=dp[c][1]=v[c].back()-v[c].front();//无论如何多要走一段L->R
		dp[c][0]+=min({dp[last][0]+abs(v[c].back()-l),dp[last][1]+abs(v[c].back()-r)});
		dp[c][1]+=min({dp[last][0]+abs(v[c].front()-l),dp[last][1]+abs(v[c].front()-r)});
      	//l-R-L r-R-L l-L-R r-L-R
		l=v[c].front();r=v[c].back();last=c;//更新 
	}
	cout<<min({dp[last][0]+abs(l),dp[last][1]+abs(r)});
	return 0;
}
```

---

### 题解 8：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Owenzjg（UID 515971）
- 发布时间：2026-10-19 19:39
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gxqtgyrq

由于题目要求必须要一个颜色全部收集完才可以收集下一个颜色，所以我们发现行走的路径可以等价为到一个颜色区间的一端扫到另一端。

所以现在的问题就是决策每一个位置是从左到右还是从右到左，考虑 DP，设当前已经考虑到了颜色 $i$，上一个颜色是 $j$，$f_{i,0}$ 是从左往右，$f_{i,1}$ 是从右往左。

发现：

$$
f_{i,0}=\min\left(f_{j,0}+|r_j-l_i|,\ f_{j,1}+|l_j-l_i|\right)+|r_i-l_i|。
$$

$$
f_{i,1}=\min\left(f_{j,0}+|r_j-r_i|,\ f_{j,1}+|l_j-r_i|\right)+|r_i-l_i|。
$$

注意颜色可以不连续，坐标可能是负数，和存储答案需要使用 `long long` 即可。

参考代码：

```cpp
#include <bits/stdc++.h>
using namespace std;

const int maxn = 2e5+10;
using ll = long long;

int l[maxn],r[maxn];
bool vis[maxn];
ll f[maxn][2];
int n;
set<int> co;

int main(){
   // freopen("_.in","r",stdin);

    ios::sync_with_stdio(0);
    cin.tie(0);

    cin>>n;
    for(int i=1;i<=n;i++){
        int p,c;
        cin>>p>>c;
        co.insert(c);
        if(vis[c]){
            l[c]=min(l[c],p);
            r[c]=max(r[c],p);
        }else{
            vis[c]=1;
            l[c]=r[c]=p;
        }
    }
    int j=0;
    for(int i=1;i<=n;i++){
        if(!vis[i]) continue;
        f[i][0]=min((ll)f[j][0]+abs((ll)r[j]-l[i]) , (ll)f[j][1]+abs((ll)l[j]-l[i])) + abs((ll)r[i]-l[i]);
        f[i][1]=min((ll)f[j][0]+abs((ll)r[j]-r[i]) , (ll)f[j][1]+abs((ll)l[j]-r[i])) + abs((ll)r[i]-l[i]);
       // cout<<i<<" "<<min(f[i][0],f[i][1])<<"\n";
       j=i;
    }
    cout<<min(f[j][0]+abs(r[j]),f[j][1]+abs(l[j]));
    return 0;
}
```

本文使用 ChatGPT 辅助检查错别字并规范 Markdown、LaTeX 排版。

---

### 题解 9：题解：AT_abc197_e [ABC197E] Traveler

- 作者：leixinranYY（UID 1244772）
- 发布时间：2026-01-15 22:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qourz801

## 思路

~~一个很裸的 DP。~~

题目要求我们经过的颜色必须是单调不降的，那么我们在走到颜色 $i$ 时，如果这个颜色没有走完，那么就不能走颜色 $i+1$。并且为了最优，我们就只能从这个颜色的球的最左边的走到最右边，或者从右往左。

所以这道题的思路就很清晰明了了，定义 $f_{i,0/1}$ 为走完颜色 $1$ 到 $i$，现在在 $i$ 颜色的最左或最右边，所走过的最大步数，转移很简单，见代码。

## 代码
```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
const int N=2e5+10,inf=1e18;
struct node { int l,r; } a[N];
struct ball { int x,c; } b[N];
int n,m,f[N][2];
bool cmp(ball x,ball y) {
	if(x.c==y.c) return x.x<y.x;
	else return x.c<y.c;
}
signed main() {
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	memset(f,0x3f,sizeof f);
	cin>>n;
	for(int i=1;i<=n;i++) a[i].l=inf,a[i].r=-inf; // 一定记得初始化！！
	for(int i=1;i<=n;i++) cin>>b[i].x>>b[i].c;
	sort(b+1,b+n+1,cmp);
	for(int i=1;i<=n;i++) {
		if(b[i].c!=b[i-1].c) a[++m].l=b[i].x;
		a[m].r=max(a[m].r,b[i].x);
	}
	f[1][0]=abs(a[1].r)+abs(a[1].r-a[1].l);
	f[1][1]=abs(a[1].l)+abs(a[1].r-a[1].l);
	for(int i=2;i<=m;i++) {
		int w=abs(a[i].r-a[i].l);
		f[i][0]=min(f[i-1][0]+abs(a[i-1].l-a[i].r)+w,f[i-1][1]+abs(a[i-1].r-a[i].r)+w);
		f[i][1]=min(f[i-1][0]+abs(a[i-1].l-a[i].l)+w,f[i-1][1]+abs(a[i-1].r-a[i].l)+w);
	}
	cout<<min(f[m][0]+abs(a[m].l),f[m][1]+abs(a[m].r));
	return 0;
}
```

---

### 题解 10：题解：AT_abc197_e [ABC197E] Traveler

- 作者：cjh_trailblazer（UID 1363645）
- 发布时间：2024-11-13 21:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/21ptk8ep

## 前言：
刷 dp 题时发现这道题还能交题解，写一发。
## 题目分析：
刚开始想了一手贪心，但是分讨太多，还假了，那么顺势考虑 dp。

考虑对于一段相同颜色的区间来说，移动的距离实际上只用关注左右端点即可，由此设计状态 $dp[i][0/1]$ 表示扫完 $i$ 颜色后所停在左端点还是右端点。

延续贪心的思路，考虑对于当前颜色和下一个颜色所覆盖的区间以及左右端点之间的距离关系，分讨转移即可（由于作者画图软件似了，就先不贴图了，以后有机会再补。）这段在代码中有详细说明，故不再解释。

注意，最后扫完是需要回到 $0$ 端点的，于是可以将两个 $0$ 分别插入左右端点数组中进行处理，这里作者所使用的是 vector 容器。  
另，记得开 long long。
## Code:
```cpp
#include<bits/stdc++.h>
#define starrail main
#define re register
#define il inline
using namespace std;
typedef long long ll;
il ll read(){
	ll w=1,s=0;char ch=getchar();
	while(!isdigit(ch)){if(ch=='-') w=-1;ch=getchar();}
	while(isdigit(ch)){s=(s<<1)+(s<<3)+(ch^48);ch=getchar();}
	return w*s;
}
const ll N=2e5+10,INF=1e18;
int n;
ll dp[N][2],l[N],r[N];
vector<ll>l2,r2;
signed starrail(){
	n=read();
	for(int i=1;i<=n;i++)
		l[i]=INF,r[i]=-INF;
	for(int i=1;i<=n;i++){
		ll x=read(),c=read();
		l[c]=min(l[c],x);
		r[c]=max(r[c],x);
	}
	l2.push_back(0);
	r2.push_back(0);
	for(int i=1;i<=n;i++){
		if(l[i]!=1e18){
			l2.push_back(l[i]);
			r2.push_back(r[i]);
		}
	}
	l2.push_back(0);
	r2.push_back(0);
	n=l2.size();
	memset(dp,0x3f,sizeof(dp));
	dp[0][0]=dp[0][1]=0;
	for(int i=0;i<n-1;i++){
		if(l2[i]<=l2[i+1])//没有交叉 
			dp[i+1][1]=min(dp[i+1][1],dp[i][0]+r2[i+1]-l2[i]);
		else if(r2[i+1]<=l2[i])//有交叉 
			dp[i+1][0]=min(dp[i+1][0],dp[i][0]+l2[i]-l2[i+1]);
		else{
			dp[i+1][1]=min(dp[i+1][1],dp[i][0]+l2[i]-l2[i+1]+r2[i+1]-l2[i+1]);
			dp[i+1][0]=min(dp[i+1][0],dp[i][0]+r2[i+1]-l2[i]+r2[i+1]-l2[i+1]);
		}
		if(r2[i]<=l2[i+1])//没有交叉 
			dp[i+1][1]=min(dp[i+1][1],dp[i][1]+r2[i+1]-r2[i]);
		else if(r2[i+1]<=r2[i])//覆盖关系 
			dp[i+1][0]=min(dp[i+1][0],dp[i][1]+r2[i]-l2[i+1]);
		else{
			dp[i+1][1]=min(dp[i+1][1],dp[i][1]+(r2[i]-l2[i+1])+(r2[i+1]-l2[i+1]));
			dp[i+1][0]=min(dp[i+1][0],dp[i][1]+(r2[i+1]-r2[i])+(r2[i+1]-l2[i+1]));
		}
	}
	printf("%lld\n",min(dp[n-1][0],dp[n-1][1]));
	return 0;
}
```

---

### 题解 11：题解：AT_abc197_e [ABC197E] Traveler

- 作者：Leaper_lyc（UID 623557）
- 发布时间：2024-08-22 12:10
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qh9nao3r

## 题目简意

现在有 $n$ 个球，每个球的位置在 $x_i$ 上，并且编号为 $c_i$。你现在从 $0$ 出发，并且每秒只能走一步，并且按照编号单调不减的顺序收集所有的球，并且最终回到 $0$。求出最短时间。

## 分析
### $\tt part1$ 初步判断

关注到需要编号单调不降地收球，那么对于同一种颜色的球，最优方案肯定是从左往右，要么从右往左收集，否则肯定会有至少一段被重复经过。

容易想到按顺序分别考虑每个颜色，进行 dp。

### $\tt part2$ 进一步思考

考虑状态怎么设。

我们目前要记录颜色种类、收集方向等状态。不妨设 $f_{i,0/1}$ 表示收集完前 $i$ 种颜色，从左/右开始收集的最小步数。不妨设每种颜色的最左和最右的球的坐标分别为 $l_i,r_i$。

转移方程显然了：

上次从左边收这次从左边收、上次从右边收这次从左边收：

$$f_{i,0}=\min\{f_{i-1,0}+|r_{i-1}-l_i|,f_{i-1,1}+|l_{i-1}-l_i|\}+|r_i-l_i|$$

上次从左边收这次从右边收、上次从右边收这次从右边收：

$$f_{i,1}=\min\{f_{i-1,0}+|r_{i-1}-r_i|,f_{i-1,1}+|l_{i-1}-r_i|\}+|r_i-l_i|$$

### $\tt part3$ 细节处理
- 有些颜色可能没有球。
- 最后要回到原点 $0$。
- 要开 `long long`。

## $\tt code$

```cpp
#include <bits/stdc++.h>
using namespace std;
const int N = 2e5 + 10;
const int inf = 1e9 + 10;
int n;
int l[N], r[N];
long long f[N][2];
bool fl[N];
signed main() {
    ios::sync_with_stdio(false), cin.tie(0), cout.tie(0);
    cin >> n;
    for (int i = 1; i <= n; i++) l[i] = inf, r[i] = -inf;
    for (int i = 1, x, c; i <= n; i++) {
        cin >> x >> c;
        l[c] = min(l[c], x), r[c] = max(r[c], x), fl[c] = true;
    }
    for (int i = 1; i <= n; i++) {
        if (!fl[i]) { // 懒得写什么 last 于是直接往后抄一遍（逃
            f[i][0] = f[i - 1][0], f[i][1] = f[i - 1][1];
            l[i] = l[i - 1], r[i] = r[i - 1];
            continue;
        }
        f[i][0] = min(f[i - 1][0] + abs(r[i - 1] - l[i]), f[i - 1][1] + abs(l[i - 1] - l[i])) + r[i] - l[i];
        f[i][1] = min(f[i - 1][0] + abs(r[i - 1] - r[i]), f[i - 1][1] + abs(l[i - 1] - r[i])) + r[i] - l[i];
    }
    cout << min(f[n][0] + abs(r[n]), f[n][1] + abs(l[n]));
}
```

---

### 题解 12：abc197 E - Traveler 题解

- 作者：world_happy（UID 408602）
- 发布时间：2023-10-13 22:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/41w350oh

# abc197 E - Traveler

## 题意

现在有 $n$ 个球，每个球的位置在 $x_i$ 上，并且编号为 $c_i$。

你现在从 $0$ 出发，并且每秒只能走一步，并且单调不减得收集所有的球，现在让你求最短时间。

## 题解

我们先考虑一种编号 $c$ 的球。

一个显然的结论是我捡完所有编号为 $c$ 的球，我结束的位置必然是这些球中的最左边或最右边。

而因为是要捡走所有球，所以我们一定会去捡走最左边和最右边的球。

假设我们此时已经捡完最左边或最右边的球时候，我们需要再去捡最右或最左边的球。

而这个移动的过程中，我们就可以把顺便把所有除了左右两边的球捡走。

所以我们就有 $dp$ 状态 $f_{i,0/1}$ 表示我捡完所有编号为 $i$ 的球，当前停留在它的左边/右边，所需要的最短时间。

我们再记录一个 $xx_{i,0/1}$ 表示最左边/右边的球的编号。

则：


$$
f_{i,0} = \min(f_{l,0} + |xx_{i,1}-xx_{l,0} |,f_{l,1} + |xx_{i,1}-xx_{l,1} |) + xx_{i,1} - xx_{i,0} 
$$
$$
f_{i,1} = \min(f_{l,0} + |xx_{i,0}-xx_{l,0} |,f_{l,1} + |xx_{i,0}-xx_{l,1} |) + xx_{i,1} - xx_{i,0}
$$

$l$ 指离 $i$ 最近的有球的编号。

答案就是：$\min(f_{l,0}+x_{l,0},f_{l,1}+x_{l,1})$。

这里的 $l$ 指编号最大的有球的编号。

因为还要走回 $1$ 节点，所以要加上最后点的坐标。 

## code


```cpp
#include <algorithm>
#include <iostream>
#include <cstring>
#include <cstdio>
#include <vector>
#include <cmath>

using namespace std;

typedef long long ll;
const int maxN = 2e5 + 10;
const int inf = (1 << 30);
ll xx[maxN][3];
ll f[maxN][3];
int n;

int main(){
    scanf("%d",&n);
    for(int i = 1 ; i <= n ; ++i)   xx[i][1] = -(xx[i][0] = inf); 
    for(ll i = 1,c,x ; i <= n ; ++i){
        scanf("%lld%lld",&x,&c);
        xx[c][0] = min(xx[c][0],x);
        xx[c][1] = max(xx[c][1],x);
        xx[c][2] = 1;
    }
    int l = 0;
    xx[0][0] = xx[0][1] = 0;
    for(int i = 1 ; i <= n ; ++i){
        if(!xx[i][2])   continue;
        f[i][0] = min(abs(xx[i][1] - xx[l][0]) + f[l][0],
                abs(xx[i][1] - xx[l][1]) + f[l][1]) + xx[i][1] - xx[i][0];
        f[i][1] = min(abs(xx[i][0] - xx[l][0]) + f[l][0],
                abs(xx[i][0] - xx[l][1]) + f[l][1]) + xx[i][1] - xx[i][0];
        l = i;
    }
    cout << min(f[l][0] + abs(xx[l][0]),f[l][1] + abs(xx[l][1])) << endl;
    return 0;
}
```

---

