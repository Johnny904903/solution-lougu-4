# AT_arc231_a [ARC231A] Two Dimensional Invader

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc231_a

## 题目描述

你是一个二维平面上的魔法战士，初始位于点 $ (0, 0) $。

现在将发生 $ N $ 个事件。第 $ i $ 个事件（$ 1 \leq i \leq N $）为：一只怪物出现在点 $ (X_i, Y_i) $，你需要选择用剑还是用魔法击败这只怪物。

- 如果你选择用剑击败怪物，则你移动到点 $ (X_i, Y_i) $。这会产生等于移动前所在点与点 $ (X_i, Y_i) $ 之间欧氏距离 $^*$ 平方的代价。
- 如果你选择用魔法击败怪物，则产生代价 $ Z_i $。此时你不移动。

求最终所需的最小总代价。

$^*$ 点 $ (a, b) $ 与点 $ (c, d) $ 之间的欧氏距离定义为 $ \sqrt{(a - c)^2 + (b - d)^2} $。

每个测试点包含 $ T $ 个测试用例。

## 输入格式

输入从标准输入按以下格式给出，其中 $ \mathrm{case}_i $（$ 1 \leq i \leq T $）表示第 $ i $ 个测试用例。

> $\begin{aligned} &T \\ &\mathrm{case}_1 \\ &\mathrm{case}_2  \\  &\vdots \\ &\mathrm{case}_T \end{aligned}$

每个测试用例按以下格式给出：

> $\begin{aligned} &N \\ &X_1 Y_1 Z_1 \\ &X_2 Y_2 Z_2 \\  &\vdots \\ &X_N Y_N Z_N \end{aligned}$

## 输出格式

输出 $ T $ 行。第 $ i $ 行（$ 1 \leq i \leq T $）表示 $ \mathrm{case}_i $ 的答案。

## 样例

### 样例输入 #1

```text
2
3
0 4 28
2 9 11
4 5 26
7
6 0 96
0 2 54
9 0 36
0 7 81
6 5 91
2 8 71
7 6 40
```

### 样例输出 #1

```text
44
231
```

## 提示

### 样例 #1 解释

- 对于第一个测试用例，最优方案是：第 1 个和第 3 个事件选择用剑击败怪物，第 2 个事件选择用魔法击败怪物。各事件如下：
    - 第 1 个事件，从点 $ (0, 0) $ 移动到点 $ (0, 4) $。代价为 $ 16 $。
    - 第 2 个事件，产生代价 $ 11 $。
    - 第 3 个事件，从点 $ (0, 4) $ 移动到点 $ (4, 5) $。代价为 $ 17 $。
- 最终总代价为 $ 16 + 11 + 17 = 44 $。

### 数据范围

- $ 1 \leq T \leq 10 $
- $ 1 \leq N \leq 250\,000 $
- $ 0 \leq X_i < 500 $（$ 1 \leq i \leq N $）
- $ 0 \leq Y_i < 500 $（$ 1 \leq i \leq N $）
- $ 1 \leq Z_i \leq 10^9 $（$ 1 \leq i \leq N $）
- 所有 $ T $ 个测试用例的 $ N $ 之和至多为 $ 250\,000 $。
- 所有输入值均为整数。

## 题解（共 10 篇，已抓取 10 篇）

### 题解 1：ARC231A - DP 优化好题

- 作者：wyyinput（UID 1077933）
- 发布时间：2026-10-05 10:50
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/2teycgmd

[link](https://atcoder.jp/contests/arc231/tasks/arc231_a)（AtCoder）

[link](https://www.luogu.com.cn/problem/AT_arc231_a)（洛谷）

首先，令 $Sum=\sum\limits_{i=1}^NZ_i$，则最小代价 $cost_{\min}$ 可以先初始化为 $Sum$。如果第 $i$ 次操作为 `sword`，上一次 `sword` 的操作为 $j$，则产生的代价为：

$$(X_i-X_j)^2+(Y_i-Y_j)^2-\sum\limits_{k=j+1}^{i-1} Z_k
$$

这样做的好处就是使用 `magic` 操作无代价。

令第 $i$ 次操作强制使用 `sword` 时前 $i$ 次操作的最小代价为 $f_i$，则有：

$$
f_i=\min\limits_{j=0}^{i-1}\big(f_j-Z_i+(X_i-X_j)^2+(Y_i-Y_j)^2\big)
$$

$$
cost_{\min}=Sum+\min\limits_{i=0}^Nf_i
$$

这样，时间复杂度为 $O(\sum N^2)$。[没有任何通过的风险](https://atcoder.jp/contests/arc231/submissions/79791359)。

考虑换一种 DP 方式。前文已经提到，`magic` 操作无代价。换句话说，原地不动，什么都不做是没有代价的。因此，定义 $dp_{x,y}$ 表示位于 $(x,y)$ 的最小代价。则每次转移时：

$$
dp_{X_i,Y_i}=\min\big(dp_{X_i,Y_i},\min\limits_{x\in[0,500)}\min\limits_{y\in[0,500)}dp_{x,y}+(X_i-x)^2+(Y_i-y)^2-Z_i\big)
$$

因为初始位于 $(0,0)$，所以 $dp_{0,0}=0$，其余赋值为 $+\infty$。

令 $P=500$，时间复杂度为 $O(P^2\sum N)$，与 $O(\sum N^2)$ 比起来看似[毫无进步](https://atcoder.jp/contests/arc231/submissions/79792694)。

令 $R_{x,y}$ 表示 $\min dp_{x,y'}+(y-y')^2$。则：

$$
dp_{X_i,Y_i}=\min \left ( dp_{X_i,Y_i},\min\limits_{x\in[0,500)}\big(R_{x,Y_i}+(X_i-x)^2\big)-Z_i\right)
$$

假设我们会怎么维护 $R$，那 $dp$ 更新这一步就可以做到 $O(P)$ 了。相比原来少了枚举 $y$ 的 $O(P)$。接下来我们考虑怎么维护 $R$。

如果 $dp_{X_i,Y_i}$ 被更新得更小了，那么枚举 $y\in[0,500)$，更新 $R_{X_i,y}$ 即可。

时间复杂度 $O(P\sum N)$。[可以通过](https://atcoder.jp/contests/arc231/submissions/79793185)。

---

### 题解 2：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：sword7level（UID 907430）
- 发布时间：2026-11-05 15:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uo0iqiw8

### 题意：
有 $n$ 只怪物依次出现，你需要击败它们，你有两种操作，一种是花费 $z_i$ 魔法攻击，不会移动位置，第二种是花费当前位置到怪物位置的欧几里得距离的平方，移动到怪物位置近战攻击。求消灭完所有怪物的最小花费。
### 题目分析：
首先我们不难想到的一种动态规划，是设 $dp_{i,0}$ 表示消灭第 $i$ 只怪物使用魔法攻击的最小代价，$dp_{i,1}$ 表示消灭第 $i$ 只怪物使用近战攻击的最小代价。我们不难发现魔法攻击不受位置限制，状态转移为：
$$dp_{i,0}\leftarrow \min{(dp_{i-1,0},dp_{i-1,1})}+z_i$$
近战攻击需要有移动，我们只能枚举之前的每个使用近战攻击移动后的位置来转移，转移方程为：
$$dp_{i,1}\leftarrow \min_{j=0}^i{dp_{j,1}+(x_i-x_j)^2+\sum_{k=j+1}^{i-1}{z_i}}$$
我们用前缀和优化可以做到 $O(n^2)$，我们发现这个 $dp$ 状态是没有前途的，我们没有办法优化位置的转移。

我们换一种思路，由于 $x$ 和 $y$ 的值域很小，我们设 $dp_{x,y}$ 表当前走到 $(x,y)$ 的最小代价。由于我们朴素 $dp$ 需要计算一段连续的 $z$ 的和是不好做的，我们可以假设魔法攻击没有代价，相当于将代价整体偏移，那么近战攻击的代价即为 $(x_i-x_j)^2+(y_i-y_j)^2-z_i$。状态转移方程和之前类似，我们还是无法通过，不过现在我们可以做一个优化，用 $r_{x,y}$ 表示 $dp_{x,y_1}+(y-y_1)^2$ 的最小值，那么这样每次更新就只用枚举 $x$ 的值域，更新完当前 $dp$ 后，枚举 $y$ 更新 $r$，可以将时间复杂度优化到 $O(500n)$，可以通过。
### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+10,M=5e2+10;
#define ll long long
inline ll read(){
	ll w=0,f=1;
	char ch=getchar();
	while(ch<'0' || '9'<ch){
		if(ch=='-') f=-1;
		ch=getchar();
	}
	while('0'<=ch && ch<='9'){
		w=(w<<3)+(w<<1)+(ch^48);
		ch=getchar();
	}
	return w*f;
}
inline void write(ll x){
	if(x<0){
		putchar('-');
		x=-x;
	} 
	if(x>=10) write(x/10);
	putchar('0'+x%10);
}
int t,n;
ll x[N],y[N],z[N],dp[M][M],r[M][M]/**,sum[N]*/;
inline ll calc(ll x){
    return x*x;
}
signed main(){
    cin.tie(0);cout.tie(0);
    t=read();
    while(t--){
        n=read();
        //sum[0]=0;
        for(int i=0;i<=500;i++){
            for(int j=0;j<=500;j++){
                dp[i][j]=1e18;
                r[i][j]=(i==0?j*j:1e18);
            }
        }
        dp[0][0]=0;
        ll sum=0;
        for(int i=1;i<=n;i++){
            x[i]=read(),y[i]=read(),z[i]=read();
            sum+=z[i];
            ll best=1e18;
            for(int j=0;j<=500;j++) best=min(best,calc(j-x[i])+r[j][y[i]]);
            dp[x[i]][y[i]]=min(dp[x[i]][y[i]],best-z[i]);
            for(int j=0;j<=500;j++) r[x[i]][j]=min(r[x[i]][j],dp[x[i]][y[i]]+calc(y[i]-j));
            //sum[i]=sum[i-1]+z[i];
        } 
        ll ans=1e18;
        for(int i=0;i<=500;i++){
            for(int j=0;j<500;j++) ans=min(ans,dp[i][j]);
        }
        ans+=sum;
        write(ans);putchar('\n');
        /**n^2做法
        for(int i=1;i<=n;i++) dp[i][0]=dp[i][1]=1e18;
        dp[0][0]=dp[0][1]=0;
        for(int i=1;i<=n;i++){
            dp[i][0]=min(dp[i-1][0],dp[i-1][1])+z[i];
            for(int j=0;j<i;j++) dp[i][1]=min(dp[j][1]+calc(x[i]-x[j])+calc(y[i]-y[j])+sum[i-1]-sum[j],dp[i][1]);
        }
        ll ans=min(dp[n][0],dp[n][1]);
        write(ans);putchar('\n');*/
    }
    return 0;
}
```

---

### 题解 3：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：stripe_python（UID 928879）
- 发布时间：2026-10-08 14:45
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/8tl264w4

记 $s_i$ 为 $z_i$ 的前缀和。不难列得平方 dp
$$
\begin{aligned}
f_i&=\min_{j < i} \left(f_{j}+s_i-s_{j}+(x_i-x_j)^2+(y_i-y_j)^2\right)\\
&=s_i+x_i^2+y_i^2+\min_{j<i} (f_j-s_j+x_j^2+y_j^2-2x_ix_j-2y_iy_j)
\end{aligned}
$$
如果像我一样猜这玩意有决策单调性就会被 A 题创飞。

但是这个题有一个重要性质——

:::::info[值域很小]
![](https://cdn.luogu.com.cn/upload/image_hosting/03bijadu.webp)
:::::

考虑按值域分桶，DP 扫描过程中维护出
$$
g_{x,y}=\min_{j<i, x_j=x} (f_j-s_j+x_j^2+y_j^2-2y_jy)
$$
只要查询
$$
f_i=s_i+x_i^2+y_i^2+\min_{x} (g_{x,y_i}-2x_ix)
$$
计算完 $f$ 后插入 $i$ 的贡献
$$
\forall y, g_{x_i,y} \gets f_i-s_i+x_i^2+y_i^2-2y_iy
$$
时间 $O(nV)$ 空间 $O(V^2)$ 可以通过。

---

### 题解 4：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：Lekker（UID 1065543）
- 发布时间：2026-10-06 20:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zstwpl95

## 题意

初始在二维平面上的 $(0,0)$ 点。依次发生 $N$ 个事件，第 $i$ 个事件有一只怪物出现在 $(X_i,Y_i)$。你可以选择两种方式之一来打败怪物：

- 从当前位置移动到 $(X_i,Y_i)$，花费为移动前位置到该点欧几里得距离的平方。

- 花费 $Z_i$，位置不变。

求完成所有事件的最小总花费。

## 题解

先考虑一个暴力做法。$N$ 个事件按顺序发生，对于第 $i$ 个事件，计算完成这个事件后到达二维平面上的每个点的最小花费。这个转移是：

- $\operatorname{cost}_{x,y}\leftarrow\operatorname{cost}_{x,y}+Z_i$ 表示不移动位置。

- $\operatorname{cost}_{X_i,Y_i}\leftarrow\operatorname{cost}_{x,y}+(x-X_i)^2+(y-Y_i)^2$ 表示从 $(x,y)$ 移动到 $(X_i,Y_i)$ 并打败怪物。

初始 $\operatorname{cost}_{0,0}=0$，对于 $(i,j)\ne (0,0)$ 的 $\operatorname{cost}_{i,j}=\infty$。

这个做法每次需要枚举每个二维平面上的点 $(x,y)$，总时间复杂度 $O(M^2\cdot N)$，其中 $M$ 为二维平面的大小。

考虑优化。只需要将时间复杂度优化至 $O(MN)$ 就是可接受的了。

首先，对于不移动位置的贡献，因为贡献是对于所有点都增加的，所以我们可以将贡献单独拎出来，最后答案加上 $\sum Z_i$。

那么移动位置的贡献就变为 $\operatorname{cost}_{x,y}+(x-X_i)^2+(y-Y_i)^2-Z_i$ 了。考虑在 $O(M)$ 的时间内求出最小的这一类贡献。

移动的距离贡献可以看成是横向移动的距离的平方，再加上纵向移动距离的平方。于是我们可以对于每一行 $h$，预处理出这一行的点横向移动到某个点 $(h,l)$ 的最小贡献 $\operatorname{mn}_{h,l}$。也就是：

- $\operatorname{mn}_{h,l}=\min_j (\operatorname{cost}_{h,j}+(j-l)^2)$。

那么再对于每一行 $h$，求出这一行到怪物所在位置的纵向移动距离即可。也就是：

- $\operatorname{cost}_{X_i,Y_i}\leftarrow\operatorname{mn}_{h,Y_i}+(h-X_i)^2-Z_i$。

考虑更新 $\operatorname{mn}$，因为它每行是单独处理的，所以对于没有修改过的 $\operatorname{cost}$，也不用修改 $\operatorname{mn}$。修改的点就只有 $\operatorname{cost}_{X_i,Y_i}$，因此只需要暴力修改第 $X_i$ 行的 $\operatorname{mn}$ 即可。复杂度也是 $O(M)$。

时间复杂度 $O(MN)$，空间复杂度 $O(M^2)$。

## 赛时代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=510;
int t,n,x,y,z,add,mn[N][N],ans;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>t;
	while(t--){
		cin>>n;
		for(int j=1;j<=500;j++){
			mn[1][j]=(j-1)*(j-1);
		}
		for(int i=2;i<=500;i++){
			for(int j=1;j<=500;j++){
				mn[i][j]=1e18;
			}
		}
		for(int i=1;i<=n;i++){
			cin>>x>>y>>z;
			x++,y++;
			int nmn=1e18;
			for(int h=1;h<=500;h++){
				nmn=min(nmn,mn[h][y]+(h-x)*(h-x)-z);
			}
			if(nmn<mn[x][y]){
				mn[x][y]=nmn;
				for(int l=1;l<=500;l++){
					mn[x][l]=min(mn[x][l],nmn+(l-y)*(l-y));
				}
			}
			add+=z;
		}
		ans=1e18;
		for(int i=1;i<=500;i++){
			for(int j=1;j<=500;j++){
				ans=min(ans,mn[i][j]);
			}
		}
		cout<<ans+add<<endl;
		add=0;
	}
	return 0;
}
```

---

### 题解 5：arc231a

- 作者：dyc2022（UID 504093）
- 发布时间：2026-10-04 23:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u7c7cl73

这种基于平衡思想的 dp 优化我真的没见过。这直接导致了我下大分，但又教会了我一个新东西。

感谢 Wxb2010 倾情讲解。
***
下文中坐标形式的 $(i, j)$ 均表示第 $i$ 行第 $j$ 个格子。

原地不动也会增加贡献很不符合人体工学。因此不妨把两种代价都同时减去 $z_i$，输出时再将答案加上 $\sum z_i$ 即可。这样不移动的代价变成了 $0$。

考虑一个 $O(n V^2)$ 的 dp：按顺序加入敌人，维护 $f_{i, j}$ 表示打完当前出现过的敌人后位于 $(i, j)$ 的最小代价。当加入一个 $(X, Y)$，容易发现由于不移动的代价是 $0$，因此只有 $f_{X, Y}$ 会发生改变。我们枚举它是从哪里走来的，贡献是容易计算的。至此做到了 $O(n V^2)$。

发现上述过程会一轮会查询 $O(V^2)$ 个位置的 dp 值，但是只修改 $1$ 个，很不平衡，需要想个办法把修改和查询的位置都平衡到 $O(V)$。

我们又发现了一个事情，就是欧几里得距离可以将横纵两个方向拆开。仍然考虑刚才那个暴力的 dp 转移：如果我们确定了 $f_{X, Y}$ 是从第 $k$ 行转移而来，那么纵向的贡献 $(X - k)^2$ 是一个定值，所以我们其实只关心 $f_{k, t} + (t - Y)^2$ 的最小值。那么我们可以直接把这个东西写进状态里：记 $g_{k, Y}$ 表示 $f_{k, t} + (t - Y)^2$ 的最小值，那么发现要得到更新后的 $f_{X, Y}$ 的值只需要查询 $O(V)$ 个 $g_{k, Y}$ 就可以了。但是更新完 $f_{X, Y}$ 后还需要更新 $g_{X, *}$，因此我们更新的 dp 值数量也是 $O(V)$ 个。

由此实现了平衡，问题在 $O((n + V) \cdot V)$ 的时间内得到解决。

代码中的 $f$ 是上述的 $g$。

```cpp
#include<bits/stdc++.h>
#define endl '\n'
#define N 506
using namespace std;
using i64=long long;
int n;
i64 sum,f[N][N];
void solve()
{
  scanf("%d",&n),sum=0;
  for(int i=1;i<N;i++)
    for(int j=0;j<N;j++)f[i][j]=2e18;
  for(int j=0;j<N;j++)f[0][j]=j*j;
  for(int x,y,z;n--;)
  {
    i64 val=2e18;
    scanf("%d%d%d",&x,&y,&z),sum+=z;
    for(int i=0;i<N;i++)val=min(val,f[i][y]+(x-i)*(x-i)-z);
    for(int i=0;i<N;i++)f[x][i]=min(f[x][i],val+(y-i)*(y-i));
  }
  i64 ans=2e18;
  for(int i=0;i<N;i++)
    for(int j=0;j<N;j++)ans=min(ans,f[i][j]);
  printf("%lld\n",ans+sum);
}
main()
{
  int T; scanf("%d",&T);
  while(T--)solve();
  return 0;
}
```

---

### 题解 6：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：f2021ljh（UID 375425）
- 发布时间：2026-10-07 20:08
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wfhodreu

[AtCoder Regular Contest 231 ABCDE - f2021ljh - 博客园](https://www.cnblogs.com/f2021ljh/p/23209166) 

#### [A - Two Dimensional Invader](https://atcoder.jp/contests/arc231/tasks/arc231_a) 

> 你是一个二维平面上的魔法战士，初始位置位于点 $(0,0)$。接下来将**依次**发生 $N$ 个事件。在第 $i$ 个事件中（$1\le i\le N$），一只怪物会出现在点 $(X_i, Y_i)$ 处，你需要选择是用**剑**还是用**魔法**来击败这只怪物：
>
> * **用剑**：位置移动到点 $(X_i,Y_i)$，代价等于移动前所在位置与点 $(X_i, Y_i)$ 之间欧几里得距离的平方。
> * **用魔法**：位置不发生移动，代价等于 $Z_i$。
>
> 请计算击败所有怪物最终所需的最小总代价。
>
> $1\le T\le10$，$\sum N\le2.5\cdot10^5$，$0\le X_i,Y_i<500$，$1\le Z_i\le10^9$。

设 $f_i(x,y)$ 表示击败当前怪物 $i$ 且位置在 $(x,y)$ 的最小代价。由于 $Z_i$ 固定，考虑**费用提前计算**，设开始时的总费用为 $\sum Z_i$，如果选了用剑，则再减去 $Z_i$。那么有
$$
f_i(x,y)=\begin{cases}
	f_{i-1}(x,y),&(x,y)\ne(X_i,Y_i),\\
	\min\{f_{i-1}(x,y),\min\limits_{x',y'}\{f_{i-1}(x',y')+(x'-x)^2+(y'-y)^2\}-Z_i\},&(x,y)=(X_i,Y_i).
\end{cases}
$$
注意我们没法每次都枚举所有 $x',y'$，但是 $(\Delta x)^2+(\Delta y)^2$ 可以拆成两部分分别计算，并且每次更新 $f$ 只对一个位置有影响。于是我们可以**预处理一维、枚举一维**，这样就把 $O(M^2)-O(1)$ 变成了 $O(M)-O(M)$，其中 $M$ 为网格边长。

设 $g(x,y)$ 表示当前从第 $x$ 行的任意一列到 $(x,y)$ 的最小代价，即
$$
\begin{aligned}
  mn(x,y)&=\min_{x',y'}\{f(x',y')+(x'-x)^2+(y'-y)^2\}\\
  &=\min_{x'}\{(x'-x)^2+\min_{y'}\{f(x',y')+(y'-y)^2\}\}\\
  &=\min_{x'}\{(x'-x)^2+g(x',y)\}.
\end{aligned}
$$
由于每次实质上只会更新一个位置，也就是 $f_i(X_i,Y_i)$，我们更新 $g$ 的时候也只需要更新第 $X_i$ 行的信息，即
$$
g_i(x,y)=\begin{cases}
	g_{i-1}(x,y),&x\ne X_i,\\
	\min\{g_{i-1}(x,y),f_i(x,Y_i)+(y-Y_i)^2\},&x=X_i.
\end{cases}
$$
进而
$$
f_i(x,y)=\begin{cases}
	f_{i-1}(x,y),&(x,y)\ne(X_i,Y_i),\\
	\min\{f_{i-1}(x,y),\min\limits_{x'}\{(x'-x)^2+g_{i-1}(x',y)\}-Z_i\},&(x,y)=(X_i,Y_i).
\end{cases}
$$
时间 $O(NM)$，其中 $M$ 为网格边长。

初值：起点为 $(0,0)$，故 $f_0(0,0)=0,g_0(0,y)=y^2$，其余 $f_0(x,y)=\infty,g_0(x,y)=\infty$。答案为
$$
\sum_{i=1}^NZ_i+\min_{x,y}\{f_N(x,y)\}.
$$
[Submission #79776377 - AtCoder Regular Contest 231](https://atcoder.jp/contests/arc231/submissions/79776377) 

:::success[参考代码 (C++)]
```cpp
#include <bits/stdc++.h>
#define f(i, a, b) for (int i = (a); i <= (b); ++i)
#define int ll
using namespace std;
typedef long long ll;
int constexpr INF = 0x3f3f3f3f3f3f3f3f;
template <typename T, typename U> constexpr bool gmn(T &a, U b) { return (b < a) ? (a = b, true) : false; }
int constexpr N = 505;
int dp[N][N], f[N][N];

void solve() {
  int n; cin >> n;
  memset(dp, 0x3f, sizeof dp), memset(f, 0x3f, sizeof f);
  dp[0][0] = 0;
  f(y, 0, 499) f[0][y] = y * y;
  int sum = 0;
  f(i, 1, n) {
    int x, y, z; cin >> x >> y >> z;
    sum += z;
    int mn = INF;
    f(x1, 0, 499) {
      gmn(mn, f[x1][y] + (x1 - x) * (x1 - x));
    }
    int val = mn - z;
    if (gmn(dp[x][y], val)) {
      f(y1, 0, 499) {
        gmn(f[x][y1], dp[x][y] + (y1 - y) * (y1 - y));
      }
    }
  }

  int ans = INF;
  f(x, 0, 499) f(y, 0, 499) gmn(ans, dp[x][y]);
  cout << ans + sum << '\n';
  return;
}

signed main() {
  cin.tie(0)->sync_with_stdio(false);

  int tt = 1;
  cin >> tt;
  while (tt--) solve();

  return 0;
}
```
:::

---

### 题解 7：AT_arc231_a 题解

- 作者：Timmylyx（UID 750943）
- 发布时间：2026-10-06 21:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/fw00hlgq

:::warning[闲话]
第一次以 1Dan 的身份涨分。
:::
:::info[题目信息]
算法：动态规划，根号分治

kenkoooo难度：$1646$

通过人数：$720$ / $1165$
:::
:::success[Hint1]
对于此类题目，可以考虑使用 DP 解决。
:::
:::success[Hint2]
可以先列出一个复杂度不正确的转移，然后优化。
:::
:::success[Hint3]
使用数据结构维护坐标。
:::
:::success[Hint4]
本题时间复杂度与 $X$ 的范围有关。
:::
:::success[Hint5]
直接维护一个暴力数据结构，并尝试平衡插入与查询的复杂度。
:::
:::success[题解]
我们设 $dp_i$ 为钦定第 $i$ 次操作为剑攻击，击败前 $i$ 只怪所用代价最小值。

初始值：$dp_0=0,X_0=0,Y_0=0$。

转移：$dp_i=\min(dp_j+sum_{i-1}-sum_j+(X_i-X_j)^2+(Y_i-Y_j)^2)$。（其中的 $sum$ 为 $Z$ 的前缀和）

答案：$\min(dp_i+sum_n-sum_i)$。

维护的数据结构：

$mn_{i,j}$ 表示所有满足 $Y_k=j$ 的位置 $k$ 中，$dp_k-sum+(i-X_k)^2$ 的最小值。

插入时只需要枚举 $i$ 并修改。

查询只需枚举 $j$ 并将 $(Y-j)^2$ 加入贡献即可。

时间复杂度 $O(n\times \max(\max(X_i,Y_i))$。

比 $10^8$ 多一点，可以通过。
:::
:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;
#define int long long
int mn[510][510],dp[250010],sum[510];
void add(int x,int y,int k){
	for (int i=0; i<=500; i++){
		mn[i][y]=min(mn[i][y],k+(i-x)*(i-x));
	}
}
int que(int x,int y){
	int res=1e18;
	for (int i=0; i<=500; i++){
		res=min(res,mn[x][i]+(y-i)*(y-i));
	}
	return res;
}
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	int t; cin>>t;
	while (t--){
		int n; cin>>n;
		memset(mn,0x3f,sizeof(mn));
		add(0,0,0);
		for (int i=1; i<=n; i++){
			int x,y,z; cin>>x>>y>>z;
			sum[i]=sum[i-1]+z;
			dp[i]=que(x,y)+sum[i-1]-sum[i];
			add(x,y,dp[i]);
		}
		int ans=1e18;
		for (int i=0; i<=n; i++){
			ans=min(ans,dp[i]+sum[n]);
		}
		cout<<ans<<"\n";
	}
}
```
:::

---

### 题解 8：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：Falling_Finch（UID 663291）
- 发布时间：2026-10-05 11:40
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/77adzf64

首先，我们注意到 $x_i<500$。假设 $x_i$，$y_i$ 的最大值是 $M$，猜测正解复杂度是 $O(NM)$。

利用 $x_i$，$y_i$ 都不大的性质，想到可以设计 $f_{i,j}$ 表示处理完当前前缀，停在 $(i,j)$ 这个点的情况。

状态转移是

$$
f_{x_i,y_i}=\min_{x,y}\left\{ f_{x,y}+(x_i-x)^2+(y_i-y)^2 \right\}-z_i
$$

这样复杂度是通过不了的。我们注意到这里有两维，代价可以拆分，于是考虑分成两部分，分别 pull 和 push。

设计状态 $F_{x,y}$ 表示最后用剑的纵坐标是 $y$，并且已经完成从该位置到横坐标 $x$ 的横向移动时，最小的额外费用。相比于 $f$，它提前保存了关于 $x$ 那一层的最小值。

转移的时候设 $mn$ 存一下目前的 $y$ 上的最小代价的情况。

$$
\text{mn} = \min_y\left\{F_{x_i,y}+(y_i-y)^2\right\}-z_i.
$$

$$
F_{x,y_i} = \min\left(F_{x,y_i},\ \text{mn}+(x-x_i)^2\right).
$$

初始化 $F_{x,0}$ 是 $x^2$。最后输出所有 $z$ 的和加上最小的 $F$。

#### 代码：
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3e5+9;
const int M=509;
ll n,x[N],y[N],z[N],f[M][M];
void solve(){
    cin>>n;
    for(int i=1;i<=n;i++) cin>>x[i]>>y[i]>>z[i];
    ll sum=0;
    for(int i=1;i<=n;i++) sum+=z[i]; 
    memset(f,0x3f,sizeof f);
    for(int X=0;X<M;X++) f[X][0]=X*X;
    for(int i=1;i<=n;i++){
        ll mn=1e18;
        for(int Y=0;Y<M;Y++) mn=min(mn,f[x[i]][Y]+(Y-y[i])*(Y-y[i]));
        for(int X=0;X<M;X++) f[X][y[i]]=min(f[X][y[i]],mn-z[i]+(X-x[i])*(X-x[i]));
    }
    ll ans=1e18;
    for(int X=0;X<M;X++)
        for(int Y=0;Y<M;Y++)
            ans=min(ans,f[X][Y]+sum);
    cout<<ans<<endl;
}
int main() {
    int T;cin>>T;
    while(T--) solve();
    return 0;
}
```

---

### 题解 9：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-10-07 13:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/y1w2vhoq

其实挺简单的，考虑到 $x_i,y_i \le 500$，值域很小，我们考虑对值域做点文章，$f_{x_i,y_i}=\min(f_{j,k}+(x_i-j)^2+(y_i-k)^2-z_i)$，考虑转一维平衡下复杂度，做一下行最小值 $g_{x,y}=\min(f_{x,k}+(y-k)^2)$，于是 $f_{x_i,y_i}=\min(g_{j,y_i}+(x_i-x)^2-z_i)$ 即可做到 $O(n(X+Y)+XY)$，其中 $X=Y=500$，做列最小值也可达到同样复杂度。

---

### 题解 10：题解：AT_arc231_a [ARC231A] Two Dimensional Invader

- 作者：Iruka_Okazaki（UID 507374）
- 发布时间：2026-10-07 10:03
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/huc700qq

你考虑把行和列拆开来算，即在 update 的时候我们对于每一行都只维护他列的贡献也就是 $v + (c-y)^2$，然后再计算的时候我们先枚举行，然后对于每一列去算最小代价即可也就是再加上一个 $(c-x)^2$。

复杂度 $\mathrm O(nV)$。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

const int maxn = 510;
const int inf = 1e18;
int dp[maxn][maxn],row[maxn][maxn];

void update(int r,int c,int v){for(int y = 0;y <= 500;y++)row[r][y] = min(row[r][y],v + (c - y) * (c - y));}
int query(int x,int y){int res = inf;for(int r = 0;r <= 500;r++)res = min(res,row[r][y] + (r - x) * (r - x));return res;}
void solve()
{
    int n;cin >> n;
    for(int i = 0;i <= 500;i++)for(int j = 0;j <= 500;j++)dp[i][j] = row[i][j] = inf;
    dp[0][0] = 0;for(int y = 0;y < 500;y++)row[0][y] = y * y;
    int res = 0;
    for(int i = 1;i <= n;i++)
    {
        int x,y,z;cin >> x >> y >> z;res += z;
        int ans = query(x,y) - z;
        if(ans < dp[x][y])dp[x][y] = ans,update(x,y,ans);
    }
    int ans = inf;
    for(int i = 0;i <= 500;i++)for(int j = 0;j <= 500;j++)ans = min(ans,dp[i][j]);
    cout << ans + res << '\n';
}
signed main(){int T;cin >> T;while(T--)solve();}
```

---

