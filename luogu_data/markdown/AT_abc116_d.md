# AT_abc116_d [ABC116D] Various Sushi

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc116_d

## 题目描述

现有 $N$ 个寿司。每个寿司有两个参数：“寿司种类” $t_i$ 和 “美味程度” $d_i$。您现在需要在这 $N$ 个寿司中选择吃 $K$ 个。您的 “满足感” 会被按照如下标准计算：

- 满足感是 “基础美味程度总和” 和 “多样性加成” 数值的总和。

- “基础美味程度总和” 指的是你吃的所有寿司的美味程度的总和。

- “多样性加成” 是 $x \times x$，其中 $x$ 是你吃的寿司种类 （即一共有多少种 $t$）。

您现在想要得到最大的 “满足感”。找到这个 “满足感” 的最大值。

## 输入格式

第一行为两个整数 $N$ 和 $K$。

接下来从第 $2$ 行到第 $N + 1$ 行，第 $i$ 行两个整数 $t_i$ 和 $d_i$，分别代表第 $i$ 种寿司的寿司种类和美味程度。

## 输出格式

输出您可以得到的 “满足感” 的最大值。

## 样例

### 样例输入 #1

```text
5 3
1 9
1 7
2 6
2 5
3 1
```

### 样例输出 #1

```text
26
```

### 样例输入 #2

```text
7 4
1 1
2 1
3 1
4 6
4 5
4 5
4 5
```

### 样例输出 #2

```text
25
```

### 样例输入 #3

```text
6 5
5 1000000000
2 990000000
3 980000000
6 970000000
6 960000000
4 950000000
```

### 样例输出 #3

```text
4900000016
```

## 提示

- $1 \leq K \leq N \leq 10 ^ 5$

- $1 \leq t_i \leq N$

- $1 \leq d_i \leq 10 ^ 9$

- 所有输入数据均为整数

### 样例解释 1

吃第 $1,2,3$ 个寿司时，“基础美味程度总和” 为 $9 + 7 + 6 = 22$，“多样性加成” 为 $2 \times 2 = 4$ ，得到 “满足感” 最大值为 $26$ ，可以验证不存在更好的吃法。

### 样例解释 2

吃第 $1,2,3,4$ 个寿司，可以验证不存在更好的吃法。

### 样例解释 3

注意数据可能会爆 $int$

## 题解（共 20 篇，已抓取 20 篇）

### 题解 1：[ABC116D] Various Sushi

- 作者：2huk（UID 748509）
- 发布时间：2024-02-08 20:54
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/l38tjilo

这是一道贪心问题，首先要做的是把所有寿司按照美味值从大到小排序。

这样做的目的是，在接下来的处理中数据就存在了单调性，不需要再次比较了。

假设排序后每杯寿司的美味值是这样的：

![](https://s1.ax1x.com/2023/04/25/p9nXsw4.png)

对于影响最终答案的 $x$ 和 $y$ 而言，此时的 $x$ 一定是最大的，但是 $y$ 可能会影响最终答案。

我们可以先按照这样求出前 $m$ 杯寿司的恢复值，作为一个基准，也提前预处理出其他东西。

```cpp
sort(a + 1, a + n + 1);		// 按美味值从大到小排序 

for (int i = 1; i <= m; i ++ )			// 先处理前 m 个寿司 
{
    if (!types[a[i].t]) y ++ ;			// 如果没有出现过这个种类的寿司，种类数加 1 
    types[a[i].t] ++ ;		// 这种种类的寿司数加 1 
    x += a[i].d;			// 总美味值加上了当前寿司的美味值 
}

res = x + y * y;		// 初始答案
```

上面的代码中，`a[i]` 存储的每杯寿司啡的信息（种类和美味度），`types[i]` 表示的是第 $i$ 中寿司当前出现的次数，$x$ 和 $y$ 同题意。

显然的是，如果单纯这样做肯定不是标准答案。所以我们考虑尝试寻找更大的答案。

我们已经统计出了当前 $x$ 和 $y$ 的值，那么显然的是，如果要重新选择一杯后面的寿司，删掉前面的寿司时，$x$ 一定是会减少的（也可能不变），因为上面的那条直线是单调递减的。

既然 $x$ 减少了，那么我们尝试将 $y$ 变大。

如果 $y$ 要变大，就说明种类数要加 $1$。如果当前要尝试把第 $i$ 杯寿司选择，那么我们该选择前面的哪一杯寿司来替换呢？

首先要明确的是，如果第 $i$ 杯寿司以前有和它相同种类的，也就是 `types[a[i].t] != 0`，那么第 $i$ 杯寿司是一定不选的。因为这样的 $y$ 不会增大。

接下来，对于前面的第 $k$ 杯寿司，如果要选一杯进行替换，这里进行分类分析：

- 如果第 $k$ 杯寿司的种类只出现过一次，也就是 `types[a[k].t] == 1`，那么如果把它替换了，种类 `a[k].t` 的寿司就不存在了，种类数加上第  $i$ 杯的又减去第 $k$ 杯的，相当于没有变化。所以不可取，
- 如果第 $k$ 杯寿司的种类出现过多次，也就是 `types[a[k].t] > 1`，那么如果把它替换了，种类 `a[k].t` 还是存在的，种类数加上第 $i$ 杯的但不减去第 $k$ 杯的，相当于种类数加了 $1$。符合我们的想法。

所以，如果想要 $y$ 增加就需要找到种类出现过多次的寿司，这样才能满足 $y$ 增大的思路。

如果有多个多个种类的寿司，那么选择那杯与第 $i$ 杯寿司替换呢？显然是要找到最后一个，因为最后一个出现的美味值最小，用它替换会使 $x$ 更大。

这一部分的代码：

```cpp
int k = m;

for (int i = m + 1; i <= n && k; i ++ )
{
	if (types[a[i].t]) continue;			// 如果这个种类前面出现过，就不应该继续处理 
	types[a[i].t] ++ , x += a[i].d;			// 这个种类数量加 1，总美味值加上当前的美味值 
	while (types[a[k].t] <= 1 && k) k -- ;	// 从后向前找到第一个数量出现多次（≥ 2 次）的 
	if (!k) break;							// 如果不存在出现多次的，退出 
	y ++, x -= a[k].d, k -- ;				// 种类加 1，总美味值减去出现多次的寿司的美味值，并在以后只需要在前 k - 1 个寿司中寻找 
	res = max(res, x + y * y);				// 尝试更新答案 
}

cout << res;		// 输出
```

## 代码

```cpp
#include <iostream>
#include <algorithm>

using namespace std;

#define int long long   		// long long

const int N = 1e5 + 10;

struct Node
{
	int t;		// type
	int d;		// delicious
	bool operator <(const Node &D) const		// 按美味值从大到小排序 
	{
		return d > D.d;
	}
}a[N];

int n, m, x, y, res;
int types[N];		// types[i] 表示第 i 种寿司有多少杯 

signed main()
{
	// 读入 
	cin >> n >> m;

	for (int i = 1; i <= n; i ++ )
	{
		int t, d;
		cin >> t >> d;
		a[i] = {t, d};
	}

    sort(a + 1, a + n + 1);		// 按美味值从大到小排序 

    for (int i = 1; i <= m; i ++ )			// 先处理前 m 个寿司 
    {
        if (!types[a[i].t]) y ++ ;			// 如果没有出现过这个种类的寿司，种类数加 1 
        types[a[i].t] ++ ;		// 这种种类的寿司数加 1 
        x += a[i].d;			// 总美味值加上了当前寿司的美味值 
    }

    res = x + y * y;		// 初始答案 
	int k = m;

	for (int i = m + 1; i <= n && k; i ++ )
	{
		if (types[a[i].t]) continue;			// 如果这个种类前面出现过，就不应该继续处理 
		types[a[i].t] ++ , x += a[i].d;			// 这个种类数量加 1，总美味值加上当前的美味值 
		while (types[a[k].t] <= 1 && k) k -- ;	// 从后向前找到第一个数量出现多次（≥ 2 次）的 
		if (!k) break;							// 如果不存在出现多次的，退出 
		y ++, x -= a[k].d, k -- ;				// 种类加 1，总美味值减去出现多次的寿司的美味值，并在以后只需要在前 k - 1 个寿司中寻找 
		res = max(res, x + y * y);				// 尝试更新答案 
	}

	cout << res;		// 输出 

	return 0;
}

---

### 题解 2：AT4285

- 作者：Kazemaru（UID 218376）
- 发布时间：2021-12-06 21:03
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/iama5f9a

### 大意

有 $ n $ 个物品，每个物品有种类和价值。

要选择 $ k $ 个物品，使得价值和加上不同物品个数和的平方最大。

即如果的物品价值和为 $ x $ ，有 $ y $ 个不同种类的物品，贡献为 $ x + y^2 $ 。

### 思路

按价值降序，枚举选 $ i $ 个种类不同的物品，越靠前越好，再从前往后选择 $ k - i $ 个未选择的。

由于价值降序，则一定在选 $ i $ 个种类不同的物品中最优。

使用数组模拟可以做到线性。

时间复杂度 $ O(n \log_{2}n) $ 。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,s,l;
#define f(i,j,k) for(register int i=j;i<=k;++i)
#define g(i,j,k) for(register int i=j;i>=k;--i)
#define ii pair<int,int>
ii a[101010];
int t[101010];
int v[101010];
long long p,q;
int main(){
    cin>>n>>m;
    f(i,1,n){
        scanf("%d %d",&s,&l);
        a[i]=(ii){-l,s};
    }
    sort(a+1,a+n+1);
    s=1;l=0;
    f(i,1,m)q-=a[i].first;
    p=q;
    f(i,1,n){
        while(s<=n && v[a[s].second])++s;
        if(n<s)break;
        t[s]=v[a[s].second]=1;
        if(m<s){
            while(t[m] && m)--m;
            if(!m)break;
            q+=a[m--].first;
            q-=a[s++].first;
        }
        p=max(p,q+1ll*i*i);
    }
    printf("%lld\n",p);
    return 0;
}
```

---

### 题解 3：题解 AT4285 【[ABC116D] Various Sushi】

- 作者：Maxmilite（UID 274993）
- 发布时间：2020-12-02 21:04
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/nzhwu091

### Explanation

有 $N$ 个寿司，选 $K$ 个使得满足最大值。

### Solution

#### Solution 1

$N$ 个选 $K$ 个，乍一看就觉得是背包 DP。

按照背包 DP 解法，

用 $f[i]$ 表示在这 $N$ 个寿司选 $i$ 个寿司所产生的最大满足。

一开始先对所有寿司按照类型排个序，以便于算种类数。

然后按照每个物品的重量为 $1$ 直接往上套 01DP 模板、特判一下寿司种类即可。

由于会爆 $int$，记得开 $long \ long$

```cpp
#include <bits/stdc++.h>
using namespace std;
long long n, k, f[100005], val[100005];
struct node
{
    long long t, d;
    bool operator<(const node &x) const
    {
        if (t == x.t)
            return d > x.d;
        return t < x.t;
    }
} a[100005];
int main()
{
    scanf("%lld%lld", &n, &k);
    for (int i(1); i <= n; ++i)
        scanf("%lld%lld", &a[i].t, &a[i].d);
    sort(a + 1, a + n + 1);
    for (int i(1); i <= n; ++i)
    {
        if (a[i].t != a[i - 1].t) //特判寿司种类
            for (int j(k); j; --j)
            {
                if (f[j - 1] + a[i].d + (val[j - 1] + 1) * (val[j - 1] + 1) - (val[j - 1] * val[j - 1]) > f[j]) //dp
                    f[j] = f[j - 1] + a[i].d + (val[j - 1] + 1) * (val[j - 1] + 1) - (val[j - 1] * val[j - 1]), val[j] = val[j - 1] + 1;
            }
        else
            for (int j(k); j; --j)
            {
                if (f[j - 1] + a[i].d > f[j]) //dp
                    f[j] = f[j - 1] + a[i].d, val[j] = val[j - 1];
            }
    }

    printf("%lld\n", f[k]);
    return 0;
}
```

然后因为 $N \leq 10 ^ 5$，所以我们的 $O(n ^ 2)$ 成功地 T 飞了 /kk

#### Solution 2

考虑一下我们的 DP 哪里最耗时间。

对于某些寿司，加到已经有的寿司队列里不会对寿司种类数产生影响，并且他的价值比队列里的所有寿司都低。

所以对于这种寿司，我们要坚决阻止。

所以我们**小小贪心一下，先挑出来 $k$ 个价值最高的寿司，然后去判寿司种类对结果产生的影响**

好的我们开始。

1. 找出来前 $k$ 个价值最高的寿司

这里我们可以用一个优先队列来找出这些寿司。

在部分代码环节，我们不妨用 $tmp$ 来表示寿司。

用 $q$ 大根堆存储所有寿司，用 $rev$ 小根堆存储 $k$ 个寿司，以备后用

伪代码如下

```
struct Sushi
{
  long long t,d;
  bool operator<(const node &x) const
    return d < x.d;
} tmp;

priority_queue<Sushi> q;

priority_queue<Sushi, vector<Sushi>, greater<Sushi> > rev;

while (input tmp)
  q.push(tmp)

for i from 1 to k
  rev.push(q.top())
  q.pop()
```

2. 在存 $k$ 个寿司的同时，记录一下目前寿司的种类和总满足

由于 $1 \leq t_i \leq N$ 所以这里我用一个 $num$ 数组来记录每中寿司 $t$ 的数量，用一个 $cnt$ 记录总的寿司种类数，用 $sum$ 记录一下总满足

伪代码如下

```
while rev.push(q.top())

    if num[q.top().t] == 0
        cnt++

    num[q.top().t]++
    sum += q.top().d

```

3. 计算一下当前的总满足

这里我用一个 $ans$ 记录

伪代码如下

```
ans = sum + cnt * cnt
```

4. 开始判断寿司种类

首先什么样的寿司对我们的答案可能有贡献呢？

##### 这个寿司带来的 “多样性加成” 的收益大于 “基础美味程度总和” 的损失。

所以我们的目标就很明确了。

对于带不来 “多样性加成” 的寿司，我们直接扔掉。

对于带的来 “多样性加成” 的寿司，我们去找到现有的 $k$ 个寿司中 **去掉不会对现有种类造成影响且价值最小的** 寿司，将两寿司交换。

伪代码如下

```
while q.size() && rev.size()
    if num[q.top().t] != 0 // 寿司没有带来 “多样性加成”，不能要，去掉
        q.pop()
        continue
    if num[rev.top().t] == 1 // 去掉该寿司会对现有种类造成影响，不能去，找当前的下一个寿司
        rev.pop()
        continue
// 这样可以找到符合要求的两个寿司交换
```

找到了以后，我们进行交换，计算交换后是否满足

>_这个寿司带来的 “多样性加成” 的收益大于 “基础美味程度总和” 的损失。_

且计算新的总满足，和原来的比较。

伪代码如下

```
    num[rev.top().t] --
    num[q.top().t] ++
    cnt ++
    sum -= rev.top().d
    sum += q.top().d
    ans = max (ans, sum + cnt * cnt)
```

最终找到最大的总满足，得到正解。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
long long n, k, ans, cnt, num[100005], sum;

struct node
{
    long long t, d;
    bool operator<(const node &x) const
    { return d < x.d; }
    bool operator>(const node &x) const
    { return d > x.d; }
} tmp;

priority_queue<node> q;
priority_queue<node, vector<node>, greater<node>> rev;

int main()
{
    scanf("%lld%lld", &n, &k);
    for (int i(1); i <= n; ++i)
    {
        scanf("%lld%lld", &tmp.t, &tmp.d);
        q.push(tmp);
    }
    for (int i(1); i <= k; ++i)
    {
        if (num[q.top().t]++ == 0)
            cnt++;
        sum += q.top().d;
        rev.push(q.top());
        q.pop();
    }
    ans = sum + cnt * cnt;
    while (q.size() && rev.size())
    {
        if (num[q.top().t] != 0)
        {
            q.pop();
            continue;
        }
        if (num[rev.top().t] == 1)
        {
            rev.pop();
            continue;
        }
        num[rev.top().t]--;
        num[q.top().t]++;
        cnt++;
        sum -= rev.top().d;
        sum += q.top().d;
        rev.pop();
        q.pop();
        ans = sum + cnt * cnt > ans ? sum + cnt * cnt : ans;
    }
    printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 4：ABC116D

- 作者：Magus（UID 701460）
- 发布时间：2026-02-07 16:59
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/e86gvkec

其实和 CSP-S2025 的 T1 有点相似。我们先抛开那个种类不看，按照 $d$ 从大到小排个序取前 $K$ 个寿司，把这个初始的答案算出来。

这显然不是正确答案，因为取其他种类的一些寿司可能会让答案增大。于是我们想怎么扔选好的一些寿司。数组已经是有序的了，我们就从第 $K+1$ 个开始选，这样保证了新加进来的寿司的 $d$ 一定是最大的。如果该寿司种类之前已经选过了，那么选这个一定不优，因为它并不会使“多样性加成”增大，并且前面有一个 $d$ 比它大的，否则可以选。

那么扔哪个呢？分讨一下：

+ 如果扔掉的这个寿司的种类中只选了一个，那么不能扔，因为它并不会使“多样性加成”增大。
+ 如果扔掉的这个寿司的种类选了大于等于一个，那么可以扔，因为它会使“多样性加成”增大。

这样思路就很清晰了，我们在选的寿司中扔满足以上条件，而且 $d$ 尽可能少的，扫一遍取个 $\max$ 这题就做完了。时间复杂度 $\mathcal{O}(n \log n)$，因为排序。

---

### 题解 5：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：jayof13（UID 1125635）
- 发布时间：2025-11-05 11:46
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uqo9ypgt

### 题目分析
本题要求从 $n$ 个寿司中选择 $k$ 个，使“满足感”最大化。满足感的计算方式为：
- 基础美味程度总和（所选寿司的美味度之和）。
- 多样性加成（所选寿司的种类数 $x$ 的平方，即 $x^2$）。

核心难点在于平衡“高美味度”和“高多样性”，因为两者对满足感的贡献需要综合考量。

### 解题思路
- 优先选择高美味度寿司：
  - 首先将所有寿司按美味度从高到低排序，选取前 $k$ 个作为初始解。此时基础美味总和最大，但可能存在重复种类，多样性较低。
- 通过替换提升多样性：
  - 若初始解中存在重复种类的寿司，可尝试用“未选中的新种类寿司”替换“已选中的重复种类寿司”。每替换一次，种类数 $x$ 增加 $1$，多样性加成提升 $(x+1)^2-x^2$，即 $2x-1$，同时调整基础美味总和。

### 代码实现步骤
1. 预处理，就是将寿司按美味度降序排序，确保初始选择的 $k$ 个寿司基础美味总和最大。
2. 选取前 $k$ 个寿司，统计其美味度总和与种类数，得到初始满足感。
3. 准备替换列表：
  - 列表 $x$：存储前 $k$ 个中“重复种类”的寿司（优先选美味度低的，减少替换损失）。
  - 列表 $y$：存储 $k$ 之后“未选中的新种类”寿司（用于提升多样性）。
4. 迭代替换优化，即每次都用 $y$ 中的新种类寿司替换 $x$ 中的重复寿司，更新总和与种类数，记录最大满足感。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long  // 避免大整数溢出
int n,k,sum,tot,ans,cnt[100005];  // cnt记录每种寿司的选中次数
struct data{ 
    int c,f;  // c:种类，f:美味度
}a[100005];

// 按美味度从高到低排序
bool cmp(data a,data b){ 
    return a.f>b.f;
}

signed main(){
    // 输入处理
    cin>>n>>k;
    for(int i=1;i<=n;i++)
        scanf("%lld%lld",&a[i].c,&a[i].f);
    
    // 关键：先选美味度最高的前K个
    sort(a+1,a+n+1,cmp); 
    for(int i=1;i<=k;i++){
        sum+=a[i].f;  // 累加基础美味总和
        if(!cnt[a[i].c]) tot++;  // 统计新种类，更新种类数
        cnt[a[i].c]++;
    }
    ans=sum+tot*tot;  // 初始最大满足感

    // 准备替换列表
    vector<int> x,y;
    // x：前K个中可替换的重复种类（优先选美味度小的，减少损失）
    for(int i=k;i>0;i--) 
        if(cnt[a[i].c]>1) x.push_back(i);
    // y：K之后的新种类（未被选中过的）
    for(int i=k+1;i<=n;i++){
        if(!cnt[a[i].c]){ 
            cnt[a[i].c]++;
            y.push_back(i);
        }
    }

    // 替换优化：用新种类替换重复种类，提升多样性
    for(int i=0;i<min(x.size(),y.size());i++){
        sum=sum-a[x[i]].f+a[y[i]].f;  // 调整基础总和
        tot++;  // 种类数+1
        ans=max(ans,sum+tot*tot);  // 更新最大满足感
    }

    cout<<ans;
    return 0;
}
```

~~灌水：题解水完，万事大吉。~~

---

### 题解 6：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：Infinity_qwq（UID 720872）
- 发布时间：2025-10-05 12:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kx9qcj0a

#### Solution

贪心。

我们发现题目中有两个决定因素，分别是美味程度和种类。

我们发现如果考虑种类会使问题复杂化，而计算时只需要知道有多少种类就可以了。

将价值降序排列，枚举从中选 $i$ 个种类不同、价值最大的物品，再从剩下 $k - i$ 个未被选择的物品中选择替换。

具体来说，我们要选择满足以下几点要求的寿司：

- 此寿司未被选择过；

- 它要替换的寿司出现了不止一次。

感性理解一下，由于种类的贡献是平方级别的，所以我们肯定要优先考虑种类。在实现上，虽然最开始选择的不是最优解，但我们根据一步步替换可以得出正解。

对于替换的要求，都是为了让种类更多。如果不满足以上条件，种类没有变化，那么根据数组降序排序，美味值肯定会减少。

可能以上表达不清晰。看不懂或者有更好的证明可以私信我。

#### Code

```cpp
#include <iostream>
#include <algorithm>
using namespace std;

const int N = 1e5 + 10;

struct Node{
	int t,d;
}a[N];

bool cmp(Node x, Node y){
	return x.d > y.d;
}

long long n, m, x, y, res;
long long t2[N];

int main(){
	cin >> n >> m;
	for (int i = 1; i <= n; i ++ )
		cin >> a[i].t >> a[i].d;
    sort(a + 1, a + n + 1, cmp);
    for (int i = 1; i <= m; i++ ){
        if (!t2[a[i].t]) 
			y++;
        t2[a[i].t]++ ;
        x += a[i].d; 
    }
    res = x + y * y;
	int k = m;
	for(int i = m + 1; i <= n && k; i++){
		if(t2[a[i].t])
			continue;
		t2[a[i].t]++ , x += a[i].d;	
		while (t2[a[k].t] <= 1 && k)
			k--;
		if(!k) break; 
		y++, x -= a[k].d, k--;
		res = max(res, x + y * y);
	}
	cout << res;
	return 0;
}
```

注意：十年 OI 一场空，__________________。

![](https://cdn.luogu.com.cn/upload/image_hosting/1oqeg16x.png)

---

### 题解 7：AT_abc116_d 题解

- 作者：Melo.VVちゃん（UID 750292）
- 发布时间：2024-07-03 11:39
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/3gzrvbeg

事实证明，宏定义纵使有万般不好，也不会让你挂掉。
# 题目大意

描述得很清楚，略。

# 题目实现

首先咱们按美味程度由大到小排列（记住这一点），然后按题意算出这时前 $K$ 个的满足感。

需要注意的是后面我们更换寿司时它的美味程度不可能更大，所以只能在多样性上做做文章。

所以要预处理出前 $K$ 个寿司每个的种类以及出现次数。

然后再暴力枚举后 $N-K$ 个（我们记这个寿司为 $a$），此时我们讨论被选中的 $K$ 个寿司哪个可以被替换（我们记它为 $b$）：

- 若 $a$ 的种类已经出现过了，你用它替换种类不会增加，美味程度减少，不可行。

- 若 $b$ 寿司的种类只出现了 $1$ 次，如果把它替换掉，种类没变，美味程度还减少了，肯定不行。

- 所以只有在 $b$ 出现超过一次的情况下它才有可能被替换，这时算出替换前后的最大值即可。

具体细节见下：

## 代码

```cpp
#include <bits/stdc++.h>
#define f(i ,m ,n ,x) for (int i = (m) ;i <= (n) ;i += (x))
using namespace std ;
#define int long long
const int N = 1e5 + 7 ;
int n ,k ,app[N] ;
struct sushi {
	int t ;
	int d ;
	bool operator < (const sushi &cmp) const { return d > cmp.d ; }
} s[N] ;
int ans ;
template <typename T> inline void read (T &x) {
	x = 0 ;
	char ch = getchar () ;
	while (! isdigit (ch)) {
		ch = getchar () ;
	}
	while (isdigit (ch)) {
		x = (x << 1) + (x << 3) + (ch ^ 48) ;
		ch = getchar () ; 
	}
}
signed main () {
	read (n) ,read (k) ;
	f (i ,1 ,n ,1) {
		read (s[i].t) ,read (s[i].d) ;
	}
	sort (s + 1 ,s + n + 1) ;
	int x = 0 ;
	int y = 0 ;
	f (i ,1 ,k ,1) {
		if (! app[s[i].t]) {
			y ++ ;
		}
		app[s[i].t] ++ ;
		x += s[i].d ;
	} // 预处理
	ans = x + y * y ;
	int m = k ;
	f (i ,k + 1 ,n ,1) {
		if (app[s[i].t]) goto her ;
		app[s[i].t] ++ ;
		while (m && app[s[m].t] <= 1) m -- ;
		if (! m) goto her_ ;
		x += s[i].d - s[m].d ;
		y ++ ;
		m -- ;
		ans = max (ans ,x + y * y) ; 
		her : ;
	}
	her_ : ;
	cout << ans << '\n' ;
	return 0 ;
}
```

---

### 题解 8：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：_Lfy（UID 2043774）
- 发布时间：2026-10-28 14:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9y4uqj97

## 大意

有 $n$ 个寿司，每个寿司有种类和价值。要选 $k$ 个，得分 = 选中的价值之和 + 不同种类数的平方。求最大得分。

## 思路

按价值降序排序，然后先贪心地取前 $k$ 个作为初始方案。

问题在于前 $k$ 大可能全是同一种类，种类数很小，平方加成拉不上去。所以要想办法换一些同种类的寿司出去，腾出位置放新种类。

具体做法：前 $k$ 个里，同一种类只有第一个能算进种类数，后面重复的那些都是多余的。把它们扔进一个小根堆，随时可以反悔扔掉。

接着从第 $k+1$ 个往后扫，因为已经降序了，如果当前寿司的种类没出现过，说明这是这个种类里价值最高的一个，可以拿来替换。每次从堆里扔掉最小的那个，换上它，种类数就 $+1$，平方加成多了 $(x+1)^2-x^2 = 2x+1$。

每换一次更新一下答案。因为种类数变大后不一定更优，所以所有状态都要取一遍 $\max$。

时间复杂度 $O(n \log n)$。

# 代码

```cpp
#include<bits/stdc++.h>
#define int long long
std::priority_queue<int,std::vector<int>,std::greater<int>>pq;
const int N=1e5+10;
int n,k;
struct edge{
	int x,y;
}a[N];
bool cmp(edge &x,edge &y){
	return x.y>y.y;
}
bool flag[N];
signed main(){
	std::cin>>n>>k;
	for(int i=1;i<=n;i++){
		std::cin>>a[i].x>>a[i].y;	
	} 
	std::sort(a+1,a+1+n,cmp);
	int c=0,tmp=0;
	for(int i=1;i<=k;i++){
		int t=a[i].x;
		int d=a[i].y;
		if(!flag[t]){
			flag[t]=1;
			c++;
		}else{
			pq.push(d);
		}
		tmp+=d;
	}
	tmp+=c*c;
	int ans=tmp;
	for(int i=k+1;i<=n;i++){
		int t=a[i].x;
		int d=a[i].y;
		if(flag[t]){
			continue;
		}
		if(pq.empty()){
			break;
		}
		int del=pq.top();
		pq.pop();
		tmp-=del;
		tmp+=d;
		tmp+=2*c+1;
		c++;
		flag[t]=1;
		ans=std::max(ans,tmp);
	} 
	std::cout<<ans<<'\n';
	return 0;
}

---

### 题解 9：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：_czl_（UID 1465303）
- 发布时间：2025-10-30 13:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/9hzxlowe

## 题解：AT_abc116_d [ABC116D] Various Sushi

[题目Link](https://www.luogu.com.cn/problem/AT_abc116_d)

### 思路

考虑贪心。主要难点在于如何平衡美味度和多样性加成。因为多样性加成具有平方级的增长速度，然后动归似乎也做不出来。

考虑用一种替换的思路。用结构体存储数据，然后降序排序。先计算前 $k$ 个数的美味值总和，作为初始值。然后考虑用一个记录数组记录同种类寿司最大的美味值和种类为 $i$ 的寿司出现次数。

因为出现了相同种类的寿司，用一个新种类的寿司替换，显然平方对总美味值的贡献更大。所以，用两个优先队列，分别用一个大根堆 $q$ 记录选中种类的最大美味值，和一个小根堆 $r$ 记录已选中重复种类的寿司。

在记录前 $k$ 数的美味值总和时，如果发现新种类，该种类出现次数增加 $1$。

然后，那些没被选过且同种类有重复的寿司放入 $q$ 队列，用一个 $vec$ 来记录已选中且同种类有重复的寿司。

然后遍历 $vec$，如果 $vec$ 中该种类有重复寿司，按美味值降序排序，保留最大值，其他加入可替换堆。

最后贪心替换过程，用新种类替换重复种类，记录最大值。

### Code

```cpp
#include<bits/stdc++.h> 
#define int long long    
using namespace std;     
const int maxn=1e5+10;  
int n,k,cnt[maxn],mx[maxn];
struct node{
    int t,d;
}a[maxn];           
priority_queue<int> q; 
priority_queue<int,vector<int>,greater<int> > r;
bool cmp(node x,node y) 
{
    return x.d>y.d;
} 
int tot,sum1,ans;
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n>>k;
    for(int i=1;i<=n;i++)
        cin>>a[i].t>>a[i].d;
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++) 
    {
        int tmp=a[i].t;
        if(!mx[tmp]) mx[tmp]=a[i].d; 
    }
    for(int i=1;i<=k;i++) 
    {
        tot+=a[i].d;              
        if(!cnt[a[i].t]) sum1++;    
        cnt[a[i].t]++;            
    }
    for(int i=1;i<=n;i++)
        if(!cnt[i]&&mx[i]) q.push(mx[i]);
    vector<int> vec[maxn];
    for(int i=1;i<=k;i++) 
        vec[a[i].t].push_back(a[i].d);
    for(int i=1;i<=n;i++) 
	{
        if(vec[i].size()>1) 
		{
            sort(vec[i].begin(),vec[i].end(),greater<int>());
            for(int j=1;j<vec[i].size();j++) 
                r.push(vec[i][j]);
        }
    }
    ans=tot+sum1*sum1;
    while(!q.empty()&&!r.empty()) 
    {
        int tmp1=q.top(),tmp2=r.top();  
        tot=tot-tmp2+tmp1;    
        sum1++;          
        q.pop();      
        r.pop();   
        ans=max(ans,tot+sum1*sum1);
    }
    cout<<ans;
    return 0;
}
```

---

### 题解 10：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：Kenneth1（UID 1144893）
- 发布时间：2025-08-18 11:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6n4vaiee

# AT_abc116_d [ABC116D] Various Sushi

[传送门](https://www.luogu.com.cn/problem/AT_abc116_d)

## 题目大意

给定一个长度为 $N$ 的数列，其中每个数都有一个权值 $d_i$ 和一个种类 $t_i$。现在其中选 $K$ 个数，求贡献最大值。

其中贡献 $S$ 的计算为所选数的权值之和加种类数的平方。

## 题目分析

我们要同时考虑权值和种类，这太繁琐了。我们不妨先忽略种类，而只考虑权值。

很显然，只考虑权值时只需将数列依照权值降序排序，选前 $K$ 个数即可

现在，我们在考虑种类对于贡献的影响。因为相同的种类只计算一次，又因为我们开始时选的是最优的，所以为了让贡献最大，往后枚举时，已有的就不必再选，因为这时种类不变而权值和减小。同理，被替换掉的也一定是出现多次的。

## 代码

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
const int N=2e5+10;
int n,m,f[N];//f为出现次数
struct node{
	int t,k;
}a[N];//数列
bool cmp(node z,node x){
	return z.t>x.t;
}
signed main(){
//	freopen(".in","r",stdin);
//	freopen(".out","w",stdout);
	cin>>n>>m;
	for(int i=1;i<=n;i++)
		cin>>a[i].k>>a[i].t;
//输入
	sort(a+1,a+1+n,cmp);//排序
	int res=0,tot=0,cnt=0;
	for(int i=1;i<=m;i++){
		if(f[a[i].k]==0) cnt++;
		f[a[i].k]++;
		tot+=a[i].t;
	}//向后枚举答案
	res=tot+cnt*cnt;
	int w=m;
	for(int i=m+1;i<=n;i++){
		if(w==0) break;
		if(f[a[i].k]!=0) continue;
		f[a[i].k]++;
		tot+=a[i].t;
		while(f[a[w].k]<=1&&w!=0)
			w--;
		if(w==0) break;
		f[a[w].k]--;
		cnt++;
		tot-=a[w].t;
		w--;
		res=max(res,tot+cnt*cnt);
	}
	cout<<res;
	return 0;
}

```

---

### 题解 11：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：ycy1124（UID 1199534）
- 发布时间：2025-02-27 16:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/3jhr465g

### 题意
你有 $n$ 个寿司，每个寿司有一个美味值 $d_i$，和一个种类 $t_i$。当你选了 $x$ 种不同口味的寿司时能额外得到 $x^2$ 的美味值。现在你需要选择其中的 $n$ 个寿司使得总美味值最大。
### 思路
考虑贪心。发现最后选的每种寿司中一定会选同种中 $d_i$ 最大的，于是先按 $d_i$ 从大到小排个序。然后发现变成了一道类似返反悔贪心的题目。我们首先取最大的 $k$ 个作为初始假定的答案。接下来考虑如何转变到正确的答案。发现此时如果我们要额外选一个非初始答案的寿司那么这个寿司一定是未被选过的种类中最大的一个。至于为什么，我们发现如果选了一个被选过的种类，那么无论换掉哪一个寿司都一定更劣，选择其他种类中非最大的，换成最大的肯定更好。并且我们一定不会把初始答案中的某一种寿司换完。于是我们模拟这个过程，每换一个寿司统计一次答案。
### 代码
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
#define Max(a,b) a>b?a:b
#define flush() fwrite(obuf,1,O-obuf,stdout)
#define putchar(x) ((O==obuf+(1<<21))&&(flush(),O=obuf)),*O++=x
char buf[1<<23],*p1=buf,*p2=buf,obuf[1<<23],*O=obuf;
#define getchar() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<21,stdin),p1==p2)?EOF:*p1++)
__inline__ int read(){
	register int x=0,f=1;
	register char ch=getchar();
	while(!(ch>='0'&&ch<='9'))
		ch=getchar();
	while(ch>='0'&&ch<='9')
		x=x*10+(ch^48),ch=getchar();
	return x*f;
}
__inline__ void write(register int x){
    (x>9)?write(x/10):void();
    putchar((x%10)^48);
}
struct Flush{
    ~Flush(){flush();}
}_;
struct Node{
    int t,d;
}a[100005];
bool bj[100005];
inline bool cmp(Node x1,Node x2){
    return x1.d>x2.d;
}
stack<int>q;
signed main(){
    int sum=0,ans=0,js=0,n=read(),k=read();
    for(int i=1;i<=n;i++){
        a[i].t=read(),a[i].d=read();
    }
    sort(a+1,a+n+1,cmp);//排序
    for(int i=1;i<=k;i++){
        sum+=a[i].d;//记录初始答案
        if(!bj[a[i].t]){
            sum-=js*js;
            js++;
            sum+=js*js;
            bj[a[i].t]=1;
        }
        else{//如果并非唯一一个这种种类的寿司并且并不是最大的，那么可以被替换，压入栈中
            q.push(a[i].d);
        }
    }
    ans=Max(ans,sum);
    for(int i=k+1;i<=n&&!q.empty();i++){
        if(!bj[a[i].t]){//未出现过的种类
            sum-=js*js;
            sum-=q.top();//将贡献最小的替换掉
            q.pop();
            js++;
            sum+=a[i].d;
            sum+=js*js;
            ans=Max(ans,sum);//统计最大答案
            bj[a[i].t]=1;//别忘记已经出现了
        }
    }
    write(ans);
    return 0;
}
```
[AC 记录](https://www.luogu.com.cn/record/204951829)。

---

### 题解 12：AT_abc116_d [ABC116D] Various Sushi 题解

- 作者：TLEWA（UID 515129）
- 发布时间：2023-08-06 13:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/6gukk4tb

如何平衡种类与美味程度的贡献是这题的最大难点，这类题的做法也挺典的，考虑先将美味程度最大化，再在美味程度损失最小的情况下将种类逐渐往大转移。接下来我将结合我的代码来介绍我的思路：

```cpp
cin >> n >> k;
for(int i=1;i<=n;++i) {
	cin >> arr[i].t >> arr[i].d;
}

sort(arr+1,arr+1+n,cmp);

long long num=0;
long long now_ans=0,ans=0;
for(int i=1;i<=k;++i) {
	if(!t[arr[i].t]) ++num;
	else sta.push(arr[i].d);
	++t[arr[i].t];
	now_ans+=arr[i].d;
}
```
先把原数组给排序，在选取前 $k$ 美味的食物作为初始的食物选择，$num$ 这个变量是当前的种类数量。注意到我开了一个栈 $sta$ 来记录该种类已经出现过的食物的美味程度，后面转移这个 $sta$ 会用到。

```cpp
ans=now_ans+num*num;

for(int i=k+1;i<=n;++i) {
	if(!t[arr[i].t]&&!sta.empty()) { //可以增加种类数 
		++t[arr[i].t];
		now_ans+=(arr[i].d-sta.top());
		++num;
		ans=max(ans,now_ans+num*num);
		sta.pop();
	}
}
```

从第一个初始没有选择的食物开始循环，如果这个种类的食物没有被选过说明可以增加种类数，贪心地想，我们拿种类出现两次以上的美味程度最低食物与这个食物作替换，损失的美味程度最低。这个时候我们直接从 $sta$ 里面取数就可以了，但是替换完后的总满足感不一定更大，所以需要取一个最大值输出。

完整 AC 代码：

```cpp
#include<bits/stdc++.h>
using namespace std;

int n,k;

struct Node {
	long long t,d;
}arr[100005];
int t[100005]; //

bool cmp(Node a,Node b) {return a.d>b.d;}

stack<int> sta;
int main() {
	cin >> n >> k;
	for(int i=1;i<=n;++i) {
		cin >> arr[i].t >> arr[i].d;
	}
	
	sort(arr+1,arr+1+n,cmp);
	
	long long num=0;
	long long now_ans=0,ans=0;
	for(int i=1;i<=k;++i) {
		if(!t[arr[i].t]) ++num;
		else sta.push(arr[i].d);
		++t[arr[i].t];
		now_ans+=arr[i].d;
	}
	
	ans=now_ans+num*num;
	
	for(int i=k+1;i<=n;++i) {
		if(!t[arr[i].t]&&!sta.empty()) { //可以增加种类数 
			++t[arr[i].t];
			now_ans+=(arr[i].d-sta.top());
			++num;
			ans=max(ans,now_ans+num*num);
			sta.pop();
		}
	}
	
	cout << ans;
	return 0;
}

```

---

### 题解 13：题解AT_abc116_d【[ABC116D] Various Sushi】

- 作者：clo201111（UID 1123752）
- 发布时间：2026-12-12 16:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7qpcqwwf

一道简单贪心题。

### 思路
若直接背包选 $k$ 个寿司，时间复杂度为 $O(nk)$，对于 $n\leq 10^5$ 显然会超时。

考虑贪心策略：优先挑选美味程度最高的寿司，再尝试替换以换取多样性加成。

具体实现使用双堆维护：用大根堆 $q_1$ 存储所有寿司，小根堆 $q_2$ 存储已选的 $k$ 个寿司。先选出前 $k$ 个价值最高的寿司，$cnt$ 为每种寿司数量，$x$ 为基础美味总和，$y$ 为种类数，初始答案为 $x+y\times y$。

随后遍历剩余寿司，若遇到新种类寿司，则尝试替换掉已选寿司中价值最小且不影响现有种类即数量大于 $1$ 的寿司。若替换后多样性加成收益大于基础美味损失，则交换并更新答案。注意开 `long long`。

### 代码
AC Code：
```cpp
#include<iostream>
#include<stdlib.h>
#include<algorithm>
#include<string.h>
#include<numeric>
#include<vector>
#include<set>
#include<queue>
using namespace std;
struct node {
  int t,d;
  int operator<(const node n) const{
    return d<n.d;
  }
  int operator>(const node n) const{
    return d>n.d;
  }
};
int n,k,y;
long long x,ans;
int cnt[100005];
priority_queue<node> q1;
priority_queue<node,vector<node>,greater<node> > q2;
int main() {
  ios::sync_with_stdio(0);
  cout.tie(0);
  cin>>n>>k;
  for(int i=1,t,d;i<=n;i++) {
    cin>>t>>d;
    q1.push((node){t,d});
  }
  for(int i=1;i<=k;i++) {
    x+=q1.top().d;
    if(cnt[q1.top().t]==0)
      y++;
    cnt[q1.top().t]++;
    q2.push(q1.top());
    q1.pop();
  }
  ans=x+1ll*y*y;
  while(q1.size() && q2.size()) {
    if(cnt[q1.top().t]) {
      q1.pop();
      continue;
	}
	if(cnt[q2.top().t]<=1) {
	  q2.pop();
	  continue;
	}
	x-=q2.top().d;
	cnt[q1.top().t]++;
	--cnt[q2.top().t];
	y++;
	x+=q1.top().d;
    q1.pop(); q2.pop();
    ans=max(ans,x+1ll*y*y);
  }
  cout<<ans<<'\n';
}

```

[AC 记录](https://atcoder.jp/contests/abc116/submissions/78737516)

---

### 题解 14：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：Nox_Silva（UID 1344345）
- 发布时间：2026-10-06 13:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nm4n4a6d

因为看上去很难 dp ~~明明是 T 飞了~~，所以由直觉得用反悔贪心~~人话：排除了除反悔贪心以外的所有选项~~。

因为要用反悔贪心，所以考虑使用反悔贪心。直觉上来说，我们要选择美味度最大的 $k$ 个寿司，但这只是直觉，所以 WA 了。这是因为有种类数的影响。

不过我们可以先 WA 到底。首先，先将寿司按 $d_i$ 降序排序。按顺序扫描寿司，然后先选 $k$ 个最大的。之后引入反悔选项。我们可以用新的优寿司替换掉一些旧的劣寿司。容易想到，一个新的寿司 $i$ 能是新的，当且仅当其排序后不位于前 $k$ 个寿司。所以用这个寿司替换旧寿司 $j$ 时，一定有 $d_i<=d_j$，所以当且仅当 $t_i$ 是第一次出现时，寿司 $i$ 可能可以替换寿司 $j$ 以产生收益。所以有个直觉的想法，用小根堆维护此前所有其种类**非第一次**出现的寿司的美味度的最小值，记为 $v$。设此前共出现了 $t$ 种寿司，当寿司 $i$ 使得 $d_i+2t+1>v$ 时替换掉这个旧寿司。

但是这还是会 WA。容易想到，原因是当寿司 $i$ 使得 $d_i+2t+1 \le v$ 时，用寿司 $i$ 替换旧寿司会使得 $t$ 变大，于是后面的寿司可以获得比原来更大的收益，并有可能使收益在之后超过上述直觉想法。

综上所述，其实只要寿司 $i$ 使得 $t_i$ 第一次出现时就尝试替换掉旧寿司。于是得到一个优美的解法。不过因为替换后不一定立即使答案更优，所以用一个变量 $sum$ 维护当前决策下的答案，并在每次更新后与最终答案取最大值。

但是要开 long long。

最终时间复杂度 $O(n \log{n})$。

# Code
```cpp
#include <bits/stdc++.h>
using namespace std;
using ll=long long;

int main(){
	cin.tie(0)->sync_with_stdio(0);

  int n,k;
	cin>>n>>k;
	
	vector<pair<int,int>>sushi(n);
	for(auto &[d,t]:sushi)cin>>t>>d;
	
	sort(sushi.begin(),sushi.end(),greater<pair<int,int>>());
	priority_queue<pair<int,int>,vector<pair<int,int>>,greater<pair<int,int>>>q;
	ll ans=0;
	int type=0;
	vector<int>cnt(n+1);
	ll sum=0;
	for(auto &[d,t]:sushi){
		int sz=q.size();
		if(sz+type<k){
			int op=(cnt[t]==0);
			if(!op)q.emplace(d,t);
			sum+=(d+2*op*type+op);
			type+=op;
			++cnt[t];
			ans=max(ans,sum);//并不一定马上就能使答案变大
		}else{
			int op=(cnt[t]==0);
			if(!q.empty()&&op){//只要是新种类就尝试
				auto [topd,topt]=q.top();
				q.pop();
				sum-=topd;
				sum+=(d+2*type+1);
				++type;
				++cnt[t];
				--cnt[topt];
				ans=max(ans,sum);
			}
		}
	}
	
	cout<<ans;

	return 0;
}
```

---

### 题解 15：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：Engulf（UID 482728）
- 发布时间：2026-08-04 20:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n8ws5nla

双约束贪心，不妨先不管种类的 bonus，先取美味值最大的 $k$ 个。此时记不同种类带来的 bonus 为 $x^2$。

现在考虑调整，适当减小美味值，增大 bonus，为此，优先将种类 $>1$ 个，且美味值最小的，替换成美味值最大，但未在初始 $k$ 个里且从未出现过的寿司。这个过程可以用一个堆维护。

$\Theta((n+k)\log n).$

:::success[实现]
```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

#ifdef ONLINE_JUDGE
#define debug(...) 0
#else
#define debug(...) fprintf(stderr, __VA_ARGS__), fflush(stderr)
#endif

struct cmp {
    bool operator()(const pair<int, int> &u, const pair<int, int> &v) {
        return u.second < v.second;
    }
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k; cin >> n >> k;
    vector<pair<int, int>> a(n);
    for (auto &[x, y]: a) cin >> x >> y;

    sort(a.begin(), a.end(), [&](const pair<int, int> &u, const pair<int, int> &v) {return u.second > v.second;});

    priority_queue<pair<int, int>, vector<pair<int, int>>, cmp> pq;

    long long sum = 0;

    vector<int> cnt(n + 1);
    set<int> s;
    for (int i = 0; i < k; i++) {
        s.emplace(a[i].first);
        sum += a[i].second;
        cnt[a[i].first]++;
    }

    for (int i = k; i < n; i++) pq.emplace(a[i]);

    long long ans = sum + 1ll * s.size() * s.size();

    for (int i = k - 1; i >= 0; i--) {
        auto [x, y] = a[i];
        if (cnt[x] == 1) continue;
        while (!pq.empty()) {
            auto [u, v] = pq.top(); pq.pop();
            if (cnt[u]) continue;
            cnt[u]++;
            cnt[x]--;
            s.emplace(u);
            sum -= y; sum += v;
            ans = max(ans, (long long)s.size() * (long long)s.size() + sum);
            break;
        }
    }

    cout << ans << "\n";
    return 0;
}
```
:::

---

### 题解 16：ABC116D 题解

- 作者：copper_ingot（UID 538209）
- 发布时间：2025-02-05 11:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/giuk1jc6

使用贪心思想。

首先我们给寿司按美味程度从大到小排序，这样先选的寿司美味程度会高。

先选择前 $k$ 个寿司，计算这些寿司的“满足感”。此时这些寿司的美味程度之和是最高的，但是种类数不一定多。于是枚举后面的每一个寿司，尝试将其加入 $k$ 个寿司中。

当现在枚举到第 $i$ 个寿司，如果第 $i$ 个寿司的种类在 $k$ 个寿司中已经有了，那么选它并不会增加种类数，跳过。

否则我们找到**有同种类的寿司**且**美味程度最小**的寿司，将其删除换成第 $i$ 个寿司就行了。最后把现在的答案和以前的取 $\max$。

代码：

```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
struct sushi{int t, d;}a[100001];
bool cmp(sushi a, sushi b){return a.d > b.d;}
int n, k, cnt[100001], dn, tn, ans;
signed main(){
	scanf("%lld%lld", &n, &k);
	for (int i = 1; i <= n; i++) scanf("%lld%lld", &a[i].t, &a[i].d);
	sort(a + 1, a + n + 1, cmp);
	for (int i = 1; i <= k; i++){
		dn += a[i].d;
		if (!cnt[a[i].t]) tn++;
		cnt[a[i].t]++;//cnt存种类出现次数
	}//计算初始答案
	int pos = k; ans = dn + tn * tn;
	for (int i = k + 1; i <= n; i++){
		if (cnt[a[i].t]) continue;
		cnt[a[i].t]++;
		while (pos > 0 && cnt[a[pos].t] <= 1) pos--;//从后往前找
		if (!pos) break;
		cnt[a[pos].t]--;
		dn = dn - a[pos].d + a[i].d; tn++;
		ans = max(ans, dn + tn * tn);//计算并更新答案
		pos--;
	}//枚举每个寿司
	printf("%lld\n", ans);
    return 0;
}
```

---

### 题解 17：AT_abc116_d

- 作者：_shine_（UID 525141）
- 发布时间：2024-03-12 15:52
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bzuv3789

首先可以肯定的是，如果不考虑“寿司种类”一栏，则最优方案就是把美味程度前 $k$ 大的加起来。

那么现在如果加上了“寿司种类”，则有可能会有美味程度次优秀并且和之前的“寿司种类”不同的把其中美味程度前 $k$ 大的替换掉，但在这里显而易见的是不应该替换已经选中并且“寿司种类”唯一的寿司（因为新加上一个种类的美味程度不比美味程度前 $k$ 大的优秀，并且同样“寿司种类”在当前均唯一），应该考虑的是替换掉那些美味程度在选中的最后并且“寿司种类”在当前不唯一的。

但与此同时这也有可能不是最优的，所以每次替换后的结果与最先处理的应该选择其中最大的一个。

注意要进行排序，同时那些选择寻找找替换的寿司的“寿司种类”应该唯一。

注意 ```now_cnt``` 再循环中要减小（具体见代码）。
#### code
~~存在人工修改错误，切勿抄袭。~~
```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define pii pair<int,int>
#define lx first
#define ly second
const int maxn=1e5+10;
int n,k;pii a[maxn];int cnt;
map<int,int>p;int now_cnt;int num;
int all_cnt,ans;
signed main(){
	scanf("%lld%lld",&n,&k);
	for(int i=1;i<=n;++i)scanf("%lld%lld",&a[i].ly,&a[i].lx);
	sort(a+1,a+n+1,[](pii x,pii y){return x.lx>y.lx;});
	for(int i=1;i<=k;++i){
        if(p[a[i].ly]==0)cnt++;
        p[a[i].ly]++,all_cnt+=a[i].lx;
    }
	ans=all_cnt+cnt*cnt;
    // cout << all_cnt << " " << cnt << endl;
	now_cnt=k;for(int i=k+1;i<=n&&now_cnt;++i){if(p[a[i].ly])continue;
		while(p[a[now_cnt].ly]<=1 && now_cnt>=1){now_cnt--;}
        all_cnt+=a[i].lx,p[a[i].ly]++;
        if(now_cnt==0)break;
		p[a[now_cnt].ly]--,all_cnt-=a[now_cnt].lx,cnt++;now_cnt--;
		ans=max(ans,all_cnt+cnt*cnt); 
		// cout << all_cnt << " " << cnt << endl;
	}
//	cout << all_cnt << " " << cnt << endl;
	printf("%lld\n",ans);
	return 0;
}
```

---

### 题解 18：AT_abc116_d 题解

- 作者：_Gabriel_（UID 941502）
- 发布时间：2024-02-02 21:18
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/nk9dhe3s

### 思路

题意是在 $N$ 个寿司中选择吃 $K$ 个，并让“满足感”最大。

虽然看起来是 `dp`，但 `dp` 的 $n^2$ 算法是过不了这题的，接下来分析其他方法。

每个寿司都有种类和美味程度，根据题目意思，每个寿司的贡献值为 $t_i^2+d_i$。

按每个寿司的贡献值排序，选 $p$ 个种类不同的寿司，再从前往后选之前没选过的 $K-p$ 个寿司，这样可以让“满足感”达到最大。

### 代码

```c++
#include <bits/stdc++.h>
using namespace std;

typedef long long ll;
const int N = 1e5 + 10;
struct node {
	int t, d;
}a[N];
bool vis[N];
vector<int> b;
int n, k;
ll sum, cnt, ans;

bool cmp(node x, node y) {
	return x.d > y.d;
}

int main() {
    cin >> n >> k;
    for (int i = 1; i <= n; i++) {
    	cin >> a[i].t >> a[i].d;
	}
	sort(a + 1, a + n + 1, cmp);
	for (int i = 1; i <= k; i++) {
		sum += a[i].d;
		if (vis[a[i].t]) {
			b.push_back(a[i].d);
		} else {
			vis[a[i].t] = 1;
			cnt++;
		}
	}
	ans = sum + cnt * cnt;
	for (int i = k + 1; i <= n && b.size(); i++) {
		if (vis[a[i].t]) {
			continue;
		}
		sum += a[i].d - b.back();
		b.pop_back();
		vis[a[i].t] = 1;
		cnt++;
		ans = max(ans, sum + cnt * cnt);
	}
	cout << ans;
    return 0;
}
```

---

### 题解 19：题解：AT_abc116_d [ABC116D] Various Sushi

- 作者：Moya_Rao（UID 814130）
- 发布时间：2026-10-16 15:55
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vqjcgqmt

我们进行一些随机做题。

考虑先贪心选出 $d$ 值最大的 $K$ 个，并统计出其种类数，记为 $cnt$。并记和为 $sum$。

那么基础答案为 $sum+cnt^2$。我们令它为 $ans$，后面继续调整方案并尝试打擂台。

维护一个堆，存储当前那 $K$ 个的值中，不是该种类最大值的那些值。从小到大，因为我们要加入其他种类的值，那被换掉的肯定就是原来最不值的。

因为前面选最大的 $K$ 个的那里，我们已经对整个序列倒序排序了，所以我们就从第 $K+1$ 个开始枚举到第 $n$ 个，然后一一判断。

如果它所处的种类已经存在过，那么替换一定是不优的，跳过。

否则替换的原因就是因为能增加种类，在堆里面选取堆顶（堆是小根堆，选出来的是最小的）然后替换掉。更新 $sum$ 和 $cnt$。$sum$ 减去原来的并加上新的，$cnt$ 直接增加即可。

最后输出。

::::success[code]
```cpp
#include<bits/stdc++.h>
#define LL long long
#define UInt unsigned int
#define ULL unsigned long long
#define LD long double
#define pii pair<int,int>
#define pLL pair<LL,LL>
#define pDD pair<LD,LD>
#define fr first
#define se second
#define pb push_back
#define isr insert
#define _i128 __int128
using namespace std;
const int N = 2e5+5;
struct node{LL t,d;}a[N];
LL n,k,sum,cnt,ans;
bool vis[N];
priority_queue<LL,vector<LL>,greater<LL>> q;
LL read(){
    LL su=0,pp=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')pp=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){su=su*10+ch-'0';ch=getchar();}
    return su*pp;
}
bool cmp(node d1,node d2){
    return d1.d>d2.d;
}
int main(){
    n=read(),k=read();
    for(int i=1;i<=n;i++)
        a[i].t=read(),a[i].d=read();
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=k;i++){
        sum+=a[i].d;
        if(!vis[a[i].t])vis[a[i].t]=1,cnt++;
        else q.push(a[i].d);
    }
    ans=sum+cnt*cnt;
    for(int i=k+1;i<=n;i++){
        if(vis[a[i].t])continue;
        if(q.empty())break;
        LL u=q.top();q.pop();
        sum-=u,sum+=a[i].d,cnt++;
        vis[a[i].t]=1;
        ans=max(ans,sum+cnt*cnt);
    }
    cout<<ans<<"\n";
    return 0;
}
```
::::

如果本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 20：题解 - ABC116D Various Sushi

- 作者：YuTianQwQ（UID 655082）
- 发布时间：2023-05-13 17:06
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3aqvpym3

# 思路和算法

我们的目标是选择 $K$ 个寿司以最大化满足度，满足度由两部分组成：吃到的寿司的美味度总和以及吃到的寿司种类的平方。首先，我们选择最美味的 $K$ 个寿司，如果这些寿司中有重复的种类，我们将其余的最美味寿司存入优先队列，以备后续使用。然后，我们从剩下的寿司中寻找新的种类，并尝试用它们替换掉优先队列中的寿司，以此增加寿司种类的数量。

# 复杂度分析

时间复杂度：由于我们需要对寿司进行排序，并在优先队列中进行插入和删除操作，因此时间复杂度为 $N \log N$。

---

