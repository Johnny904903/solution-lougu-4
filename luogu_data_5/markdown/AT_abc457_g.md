# AT_abc457_g [ABC457G] Catch All Apples

- 难度：提高+/省选−（difficulty=5）
- 标签：动态规划 DP, 贪心, 二分, 树状数组, Dilworth 定理, 线性 DP
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc457_g

## 题目描述

有 $N$ 个苹果掉落在数轴上。第 $i$ 个苹果在时刻 $T_i$ 掉落在坐标 $X_i$。

你可以在数轴上任意位置放置若干机器人，用来收集这 $N$ 个苹果。每个机器人可以放在任意坐标上，从时刻 $0$ 开始工作，可以在数轴上自由移动，最大速度为 $1$。多个机器人可以在同一时刻占据同一坐标。机器人只有在时刻 $T_i$ 到达坐标 $X_i$ 时，才能收集第 $i$ 个苹果。

请你求出收集所有苹果所需的最少机器人数量。

## 输入格式

输入以标准输入方式给出，格式如下：

> $N$  
> $T_1$ $X_1$  
> $T_2$ $X_2$  
> $\vdots$  
> $T_N$ $X_N$

## 输出格式

输出一个整数，表示需要的最少机器人数量。

## 样例

### 样例输入 #1

```text
4
0 2
1 0
2 1
2 3
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
5
0 1
0 2
0 3
0 4
0 5
```

### 样例输出 #2

```text
5
```

### 样例输入 #3

```text
8
10 4
4 2
7 10
5 3
1 9
0 6
3 8
0 9
```

### 样例输出 #3

```text
2
```

## 提示

### 样例解释 1

所有苹果可以用两个机器人按如下方式收集：

- 将机器人 1 放在坐标 $0$，机器人 2 放在坐标 $2$。
- 时刻 $0$：机器人 2 在坐标 $2$ 收集苹果 1。
- 时刻 $1$：机器人 1 在坐标 $1$ 收集苹果 2。两只机器人都以速度 $1$ 向正方向移动，直到时刻 $2$。
- 时刻 $2$：机器人 1 在坐标 $2$ 收集苹果 3，机器人 2 在坐标 $4$ 收集苹果 4。

无法用少于两台机器人收集所有苹果，因此输出 $2$。

### 约束条件

- $1 \le N \le 3 \times 10^5$
- $0 \le T_i \le 3 \times 10^5$
- $0 \le X_i \le 3 \times 10^5$
- $(T_i, X_i) \neq (T_j, X_j)$ 且 $i \neq j$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Crazy_Cocodile（UID 952747）
- 发布时间：2026-05-10 12:13
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/6scujhhb

## 题目大意

每个苹果会在 $t_i$ 秒在 $x_i$ 这个位置上掉落，你需要派机器人在苹果正好落地时将其接住，即在 $t_i$ 时刻恰好在 $x_i$，每个机器人每秒可以移动到相邻位置或不动，机器人初始位置由你决定请问接住所有苹果所需的最少机器人数量。

## 思路

首先有一个经典的操作，就是把 $i$ 对应到 $[x_i-t_i,x_i+t_i]$，在这个区间内的位置是可以接住这个苹果的。

然后感性理解一下，随着时间的推移，~我们不禁常常追忆过去~，每个区间都会缩水，左边界和右边界都会向中靠拢一个，那么我们可以推出两个区间必须是包含关系才可以用一个机器人。

那这是为什么呢？（教一年级小朋友的语气），如果两个区间他们在缩水到不相交的时刻，如果两个区间长度都还大于等于 $1$（即没有消失），那么他们就肯定不可以用一个机器人解决。所以如果必须要一个机器人解决两个区间必须有包含关系。

那么，这道题就变简单了，接下来问题转化区间包含问题。我们直接将区间左端点从大到小排序然后就成了最长上升子序列问题了。

## 代码

```cpp
#include<bits/stdc++.h>

using namespace std;

const int MAXX = 4e5 + 5;

struct pp{
  int l, r;
} a[MAXX];

int n, t, x;
multiset<int> zrr;

bool cmp(pp a, pp b){
  if(a.l != b.l) return a.l > b.l;
  return a.r < b.r;
} 

int main(){
  cin >> n;
  for(int i = 1; i <= n; i++) cin >> t >> x, a[i] = {x - t, x + t};
  sort(a + 1, a + 1 + n, cmp);
  for(int i = 1; i <= n; i++){
    auto num = zrr.upper_bound(a[i].r);
    if(num != zrr.begin()) zrr.erase(--num);
    zrr.insert(a[i].r);
  }
  cout << zrr.size();
  return 0;
} 
```

完结，撒花*★,°*:.☆(￣▽￣)/$:*.°★* 。

---

### 题解 2：ABC457G

- 作者：Register_int（UID 406941）
- 发布时间：2026-05-09 21:44
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/40hex2gs

何意味？

相信大家都做过猫和老鼠，看到这种题就知道要把坐标系旋转四十五度了。然后每个机器人就变成了只能往上或往右走，建图后等价于求最小链覆盖。那求最长反链即最长下降子序列即可。时间复杂度 $\mathcal{O}(n\log n)$。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

int n;

int main() {
    scanf("%d", &n); vector<pair<int, int>> a;
    for (int i = 1; i <= n; i++) {
    	int t, x; scanf("%d%d", &t, &x);
    	a.emplace_back(t + x, t - x);
	}
	sort(a.begin(), a.end()); vector<int> dp;
	for (auto _ : a) {
		auto it = lower_bound(dp.begin(), dp.end(), -_.second);
		if (it == dp.end()) dp.emplace_back(-_.second);
		else *it = -_.second;
	}
	printf("%u", dp.size());
}
```

---

### 题解 3：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Shellchen（UID 935896）
- 发布时间：2026-05-10 19:44
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/y514or1e

注意到，一个机器人可以从苹果 $i$ 移动到苹果 $j$ 的条件是：$|X_i-X_j|\le T_j-T_i$。拆开绝对值就有 $T_i-T_j \le X_i-X_j \le T_j-T_i$，即 $X_i-T_i\ge X_j-T_j$ 且 $X_i+T_i \le X_j+T_j$。

令 $L_i=X_i-T_i,R_i=X_i+T_i$。那么 $i$ 能走到 $j$ 的条件就是 $L_i \ge L_j$ 且 $R_i \le R_j$。那么根据 Dilworth 定理，答案就是按 $R_i<R_j$ 第一关键字，$L_i>L_j$ 第二关键字排序苹果序列后，$L$ 的最长上升子序列。

LIS 可以使用贪心 + 二分求，复杂度 $O(n \log n)$。
:::success[code]
```
#include<bits/stdc++.h>
using namespace std;
#define int long long
#define fi first
#define se second
#define lowbit(x) ((x)&(-(x)))
const int N=3e5+10,mod=998244353;
pair<int,int>a[N]; 
bool cmp(pair<int,int>x,pair<int,int>y)
{
	if(x.fi!=y.fi) return x.fi<y.fi;
	return x.se>y.se;
}
int cur,b[N];
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	int n;
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		int t,x;
		cin>>t>>x;
		a[i]={x-t,x+t};
	}
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++)
	{
		int p=lower_bound(b+1,b+cur+1,a[i].se)-b;
		if(p==cur+1) b[++cur]=a[i].se;
		else b[p]=a[i].se;
	}
	cout<<cur;
	return 0; 
}
```
:::

---

### 题解 4：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：LJQ0808（UID 1284873）
- 发布时间：2026-05-10 19:23
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/kmp851x5

[传送门](https://www.luogu.com.cn/problem/AT_abc457_g)

# 题解

对于两个苹果 $(T_1,X_1)$ 和 $(T_2,X_2)$ 来说，

一个机器人能同时接到它们当且仅当存在一条速度小于等于 $1$ 的路径经过这两点。

故有

$$\left\vert X_2-X_1\right\vert\le\left\vert T_2-T_1\right\vert$$

这个式子。

令 

$$u=T+X,v=T-X$$

变为切比雪夫距离。

变为

$$\max(\left\vert u_2-u_1\right\vert,\left\vert v_2-v_1\right\vert)\ge T_2-T_1$$

这个式子。

假设有 $T_2\ge T_1$ 关系，则有 $u_2\ge u_1,v_2\ge u_1$ 关系。

也就是说：同一个机器人能回收的苹果，在 $(u,v)$ 平面上必须同时满足 $u$ 和 $v$ 不下降。

根据 Dilworth 定理：最小链覆盖等于最大反链的大小等于最长严格下降子序列的长度。

AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
using ll=long long;
const int N=3e5+5;
int n;
struct Node{
	int x,y;
	bool operator<(const Node &nd)const{
		return x==nd.x?y<nd.y:x>nd.x;
	}
};
Node a[N];
signed main(){
	//HAPPY!
	ios_base::sync_with_stdio(0);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		int x,y;
		cin>>x>>y;
		a[i]={y-x,y+x};
	}
	sort(a+1,a+n+1);
	vector<int> res;
	for(int i=1;i<=n;i++){
		int val=-a[i].y;
		auto it=lower_bound(res.begin(),res.end(),val);
		if(it==res.end()){
			res.push_back(val);
		}
		else{
			*it=val;
		}
	}
	cout<<res.size()<<"\n";
	return 0;
}
```

---

### 题解 5：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：CommandSR（UID 844860）
- 发布时间：2026-05-10 13:35
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/imsenx7g

感谢这题让我上蓝。

## Solution

一个机器人能从 $i$ 走到 $j$ 需要 $|x_i-x_j|\le t_j-t_i$，即：

$$x_i-x_j\le t_j-t_i\land x_j-x_i\le t_j-t_i$$

$$x_i+t_i\le x_j+t_j\land t_i-x_i\le t_j-x_j$$

所以把每一个苹果看成一个点 $(t_i+x_i,t_i-x_i)$，一个机器人接的所有苹果必须满足二维偏序。

接下来需要用最少的机器人覆盖所有点，问题变成了 [P1020](https://www.luogu.com.cn/problem/P1020) 的第二问的二维版本。

我们以 $t_i+x_i$ 为第一关键字，以 $t_i-x_i$ 为第二关键字排序，然后提取出序列 $c_i=t_i-x_i$。

根据 dilworth 定理，求这个序列 $c$ 的最长下降子序列就是答案。

求最长下降子序列需要 $O(n\log n)$ 的方法，这里不做讲解。


[提交记录](https://atcoder.jp/contests/abc457/submissions/75668310)

---

### 题解 6：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Awakend_Wolf_Kng（UID 1817781）
- 发布时间：2026-05-10 11:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ywuwyozf

### 题目分析
#### 第一步 转化
首先，机器人可以以右方向任意速度 $v$ 移动，而 $v \leq 1$，并且苹果的时间与位置均为**整数**（少了一个都不行），所以你在小数时间出现在这个位置或者这个时间出现在小数位置都不能拿到苹果，所以，机器人的移动可简化为
- 往右移一格；
- 不动；
- 往左移一格。

#### 第二步 推理
如果机器人的位置为 $0$，那么其可以捡到的苹果数量为每个苹果的 $t-x$ 按输入顺序给的最长上升子序列。

那么，如果位置不为 $0$，那么存储 $t-x$ 的数组(设为 $b$)又该按哪种顺序排序呢？

注：以后无说明则 $(x,y)$ 表示机器人在时间 $y$ 出现在位置 $x$。

假设机器人要先后收集苹果 $i$ 和苹果 $j$（假设 $t_i\geq t_j$）。

机器人从 $(x_i,t_i)$ 移动到 $(x_j,t_j)$，需要满足条件：$|x_j−x_i|\geq t_j−t_i$，这个不等式等价于：$t_j−t_i\geq|x_j−x_i|$。

如果上述条件成立，说明同一个机器人可以在收集完苹果 $i$ 后，及时赶到苹果 $j$ 的位置进行收集。

换句话说，机器人能从 $i$ 到 $j$（$t_i\leq t_j$）的条件是：
- $t_j−t_i≥x_j−x_i \to t_i+x_i≤t_j+x_j$；
- $t_j−t_i≥−(x_j−x_i) \to t_i−x_i≤t_j−x_j$。

其实这就是刚才的不等式。

注：这里的 $i$、$j$ 均为苹果编号。

所以，我们令 $a_i=t_i+x_i,c_i=t_i-x_i$，那么只有 $a_i\leq a_j$ 并且 $c_i \leq c_j$ 成立，才能用一个机器人收集苹果 $i$ 与苹果 $j$。
#### 第三步 分析算法
首先，一个数组需要用至少 $k$ 个最长上升子序列（这里上升是指任何条件，并不一定是严格上升）覆盖，则 $k$ 为这个数组最长下降子序列（这里的下降与之前的上升相对）的长度。

所以，我们只需要对每个苹果的 $a$ 数组作为第一关键字，$b$ 数组作为第二关键字升序排序，在求 $b$ 数组的最长下降子序列即可。

问题来了，如何求 $b$ 的最长下降子序列？

答案很简单，把 $b$ 的每个元素都取负，设为数组 $-b$，再求 $-b$ 的最长上升子序列即可。

注意，这里的 $n$ 高达 $3 \times 10^5$，需要用 $\Theta(n \log n)$ 的算法才能 AC。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
struct node{
    int a,b;
}a[300001];
bool cmp(node a,node b){
    if(a.a!=b.a) return a.a<b.a;
    return a.b<b.b;
}
int b[300001];
int f[300001];
int tp;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        int x,t;
        cin>>t>>x;
        a[i].a=x+t;
        a[i].b=t-x;
    }
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++){
        a[i].b=-a[i].b;
        b[i]=a[i].b;
    }
    for(int i=1;i<=n;i++){
        if(tp==0||b[i]>f[tp]){f[++tp]=b[i];}
        else{
            int ns=lower_bound(f+1,f+tp+1,b[i])-f;
            f[ns]=b[i];
        }
    }
    cout<<tp;
}
```
对应的提交记录为[这个](https://atcoder.jp/contests/abc457/submissions/75671254)。

---

### 题解 7：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：std__int64_t（UID 1713700）
- 发布时间：2026-05-12 13:24
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/qlsowfrl

这个彩笔第二次场 G，发题解庆祝一下。

如果 $i$ 和 $j$ 能被同一个机器人接到（左 $i$ 右 $j$），说明 $x_j-x_i\le |T_j-T_i|$，去绝对值再移项可以得到：

$$
\begin{cases}
T_j-x_j\ge T_i-x_i\\
T_j+x_j\ge T_i+x_i
\end{cases}
$$

令 $a_i=T_i-x_i,b_i=T_i+x_i$，这样 $i$ 和 $j$ 组成了二维偏序关系。然后我们需要把它划分成一些链。

根据 Dilworth 定理“最小链划分等于最大反链长”（此事在 P1020 中就有记载），于是按照 $a$ 为第一关键字，$b$ 为第二关键字从小到大排序求最长下降子序列即可。

[code](https://atcoder.jp/contests/abc457/submissions/75654504)。

---

### 题解 8：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：MitchellZhong（UID 744534）
- 发布时间：2026-05-10 14:53
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/sbzgyd5e

# Solution of abc457G

## 题意

你要在数轴上放 $n$ 个机器人，位置随意。

每个机器人每秒移动最多 $1$ 个单位。机器人可以重合。如果一个机器人 $T_i$ 秒时在坐标 $X_i$，那么它可以收集苹果 $i$。

求最少要多少个机器人才可以摘到所有苹果。

## 思路

#### 观察

如果机器人想要先收集苹果 $i$，再去收集苹果 $j$，那么必须满足：

1. $T_j\ge T_i$
2. $|X_j-X_i|\le T_j-T_i$

#### 变形

经典变形：

设 $U_i=T_i+X_i$，$V_i=T_i-X_i$。

所以条件：

$$|X_j-X_i|\le T_j-T_i$$

等价于：

$$U_j\ge U_i$$

$$V_j\ge V_i$$

#### 问题转化

所以说如果机器人想要先收集苹果 $i$，再去收集苹果 $j$，必须保证二元组 $(U_i,V_i)$ 不降。

那么我们发现如果按 $U$ 为第一关键字排序后答案就是把 $V$ 划分成最少个非降子序列的答案。

#### 解决问题

根据我的做题经验：

我发现这个值就是 $V$ 的最长严格下降子序列长度。

这个值非常好求，套一下最长上升子序列的板子就行。

## 代码

```cpp
#include <bits/stdc++.h>
// #pragma GCC optimize(3,"Ofast","inline")
//已去除快读优化
#define endl '\n'
using namespace std;
int n;
struct node{
    int u,v;
};
bool cmp(node a,node b){
    return a.u<b.u || (a.u==b.u && a.v<b.v);
}
node a[300005];
int f[300005];
int len=0;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        int x,y;
        cin>>x>>y;
        a[i]={x+y,x-y};
    }
    sort(a+1,a+1+n,cmp);
    for(int i=1;i<=n;i++){
        int x=-a[i].v;
        if(!len || f[len]<x){
            f[++len]=x;
        }else{
            int p=lower_bound(f+1,f+1+len,x)-f;
            f[p]=x;
        }
    }
    cout<<len<<endl;
    return 0;
}
```

完结撒花！！！

---

### 题解 9：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-05-11 21:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/jxiytrrt

这道题赛时直接快速切掉。

首先发现是一个苹果，能收集它的机器人的起点肯定在 $[X_i-T_i,X_i+T_i]$ 区间内。

然后如果两个苹果能被同一个机器人收集，那么他们的区间肯定是包含关系。

所以这个偏序直接构造最小链覆盖问题，也就是最大反链。

---

### 题解 10：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：BGM114514（UID 705058）
- 发布时间：2026-05-11 20:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/xs02x9ot

假设一个机器人**先后**捡到苹果 $i,j$。

那么由于机器人的速度为 $1$，所以两个苹果的掉落地点距离不能超过时间差。

设两个苹果掉落时间分别为 $T_i,T_j$，坐标为 $X_i,X_j$。

也就是 $|X_i-X_j|\le |T_i-T_j|$。

注意到先捡 $i$，再捡 $j$，所以 $T_i\le T_j$。

化简式子，得到

$$|X_i-X_j|\le T_j-T_i$$

拆开绝对值，

$$
\begin{cases}
X_i-X_j\le T_j-T_i\\
X_j-X_i\le T_j-T_i
\end{cases}
$$

化简，

$$
\begin{cases}
X_i+T_i\le X_j+T_j\\
X_j-T_j\le X_i-T_i
\end{cases}
$$

现在的限制变成了对于每个苹果的两个参数 $X_i-T_i$ 与 $X_i+T_i$ 的关系，我们发现这个约束很像区间的包含关系诶，令 $X_i-T_i \overset{\mathrm{def}}{=} L_i$，且 $X_i+T_i \overset{\mathrm{def}}{=} R_i$，则一个机器人能先后收集苹果 $i,j$ 的限制转化为区间 $[L_j,R_j]$ 包含于区间 $[L_i,R_i]$。

也就是说一个机器人初始能选任意一个区间，之后选的区间只能包含于上一个被选中区间。

这是一个非常经典的模型，我们把每个区间按第一关键字左端点升序，第二关键字右端点降序来排序，可得一个机器人选的区间 $R$ 端点必定是一个非严格单调递减子序列。

由 Dilworth 定理，最少划分序列数 = 最长严格递增的 $R$ 长度。

综上，我们只需排序后对 $R$ 求最长上升子序列即可。

# Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn=3e5+5;
int n,m;
struct inv{
	int l,r;
}a[maxn];
bool cmp(inv x,inv y){//排序
	return (x.l==y.l)?x.r>y.r:x.l<y.l;
}
int tmp[maxn],len;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		int x,t;cin>>t>>x;
		a[i].l=x-t,a[i].r=x+t;
	}
	sort(a+1,a+n+1,cmp);
	// LIS
	for(int i=1;i<=n;i++){
		int pos=lower_bound(tmp+1,tmp+len+1,a[i].r)-tmp;
		if(pos!=len+1)tmp[pos]=a[i].r;
		else tmp[++len]=a[i].r;
	}
	cout<<len<<endl;
	return 0;
}
```

---

### 题解 11：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-05-11 11:11
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/btps1nnk

[题目 link](https://atcoder.jp/contests/abc457/tasks/abc457_g)

我们注意到如果机器人要从先捡苹果 1 再捡苹果 2，那么两者须满足的关系式为：

$$
|X_1 - X_2| \le T_2 - T_1 
$$

拆开绝对值，得：

$$
\begin{cases}
    T_1 - X_1 \le T_2 - X_2 \\
    T_1 + X_1 \le T_2 + X_2
\end{cases}
$$

我们可以建出新图，设 $x_i = T_i - X_i$ 且 $y_i = T_i + X_i$。那么一个机器人若能先捡 $i$ 再捡 $j$，两点就需满足 $x_i \le x_j$ 且 $y_i \le y_j$ 的偏序关系。我们发现这是一个最小链覆盖数量问题，可以转换为最长下降子序列，dp 即可。

:::info[关于最小覆盖链问题]


链：一组点，互相都能到达（即：$u$ 增加时，$v$ 也增加）。

反链：一组点，其中任意两点都无法通过机器人到达（即：$u$ 增加时，$v$ 反而减小）。

覆盖链的数量应该等于最长反链，感性理解应该不难。最长反链显然是个最长下降子序列。

:::

[code](https://atcoder.jp/contests/abc457/submissions/75715883)

---

### 题解 12：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：lzm2025（UID 1819921）
- 发布时间：2026-05-10 19:51
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/z01xamat

第二次场切 G，但是有原题。

## 题意简述
有 $n$ 个苹果，第 $i$ 个苹果在时间 $t_i$ 落到位置 $x_i$。一个机器人能捡到苹果 $i$ 当且仅当它在时间 $t_i$ 时恰好在位置 $x_i$。机器人的最大速度为 $1$，你可以在时间 $0$ 的时候在任意位置放置机器人，问多少个机器人能拾取所有苹果。

## 思路
一个机器人捡到苹果 $i$ 后能捡到苹果 $j$ 当且仅当 $|x_i - x_j| \le t_j - t_i$。将其变形得到：

$$x_j - t_j \le x_i - t_i \le x_i + t_i \le x_j + t_j$$

由此我们定义二维偏序 $i \preceq j$ 等价于上述条件成立，显然这个偏序关系是存在传递性的。

原问题等价于在偏序意义下的最小链覆盖的链数。根据 Dilworth 定理，它又等于最长反链长度。记 $l_i = x_i - t_i$，$r_i = x_i + t_i$，则 $i \npreceq j$ 等价于 $l_i < l_j$ 或 $r_i > r_j$。

我们将所有苹果按 $l_i$ 升序排列（$l_i$ 相同按 $r_i$ 升序排列），此时 $i \npreceq j(i < j)$ 等价于 $r_i > r_j$。故对于一条反链 $(p_1,p_2,\dots,p_k)$ 一定有 $r_{p_1} > r_{p_2} > \dots > r_{p_k}$。问题等价于在 $\{r_n\}$ 上求最长严格下降子序列的长度，不难在 $O(n \log n)$ 内解决。

## 代码
思路理清了代码并不难写。
```cpp
#include <bits/stdc++.h>
using namespace std;
int n;
struct node {
  int t, x, l, r;
  node(int _t = 0, int _x = 0) : t(_t), x(_x) {}
  bool operator<(const node &oth) const {
    if (l == oth.l)
      return r < oth.r;
    else
      return l < oth.l;
  }
} a[300007];
int lst[300007]; // 长度为 i 的子序列，结尾的最小值
int len = 0, pos; // len 为长度
signed main() {
  cin.tie(nullptr);
  cout.tie(nullptr);
  ios::sync_with_stdio(false);
  cin >> n;
  for (int i = 1; i <= n; i++) {
    cin >> a[i].t >> a[i].x;
    a[i].l = a[i].t - a[i].x;
    a[i].r = a[i].t + a[i].x;
  }
  sort(a + 1, a + n + 1);
  for (int i = 1; i <= n; i++) { // 求最长严格下降子序列
    pos = lower_bound(lst + 1, lst + len + 1, -a[i].r) - lst;
    lst[pos] = -a[i].r;
    if (pos > len)
      len++;
  }
  cout << len << '\n';
}
```

---

### 题解 13：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Wei_Han（UID 658884）
- 发布时间：2026-05-10 16:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/i1xbgqw9

建出坐标系，机器人的移动就是在坐标系中向左上或右上走一步，将坐标轴旋转 $45$ 度，那么每次就只能向右或向上走一步，将所有可达的点之间建边，问题等价于求 $\text{DAG}$ 的最小链覆盖，根据 $\text{Dilworth}$ 定理，最小链划分等于最大反链长度，求所有点的最长下降子序列即可。

点旋转 $45$ 度就是 $(x,y) \to (x+y,x-y)$。

[$\text{Submission}$](https://atcoder.jp/contests/abc457/submissions/75691950)

---

### 题解 14：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：liangliang517（UID 1005779）
- 发布时间：2026-05-10 14:22
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/s4iu2tpp

## 思路
首先如果机器人再收集完苹果 $i$ 后还能再去收集苹果 $j$，当且仅当 $T_j - T_i \ge \left | X_j - X_i \right |$，去掉绝对值后就变成了 $T_j - T_i \ge X_j - X_i \& T_j - T_i \ge X_i - X_j$，再次化简就变成了 $T_j - X_j \ge T_i - X_i \& T_j + X_j \ge T_i + X_i$。那么我们设 $a_i = T_i - X_i,b_i = T_i + X_i$，式子就又变成了 $a_j \ge a_i \& b_j \ge b_i$。

接下来我们先将 $a_i$ 和 $b_i$ 绑定为一个结构体，然后对于每个 $i$ 我们按 $a_i$ 从小到大排序。那么问题就变成了求在 $b$ 序列中至少要用多少个单调不降子序列才能将所有的数都覆盖住，显然直接二分就能解决。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
struct draw{
	long long l,r;
}a[300010];
long long n,l,r,z;
vector<long long> v;
bool cmp(draw shu1,draw shu2){
	if(shu1.l<shu2.l) return 1;
	if(shu1.l==shu2.l) return shu1.r<shu2.r;
	return 0;
}
int main(  ){
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>l>>r;
		a[i].l=l+r;
		a[i].r=l-r;
	}
	sort(a+1,a+n+1,cmp);
	for(int i=1;i<=n;i++){
		if(v.empty( )) v.push_back(a[i].r);
		else if(v[v.size( )-1]>a[i].r) v.push_back(a[i].r);
		else{
			l=0,r=v.size( )-1;
			while(l<=r){
				z=(l+r)/2;
				if(v[z]<=a[i].r) r=z-1;
				else l=z+1;
			}
			r++;
			v[r]=a[i].r;
		}
	}
	cout<<v.size( )<<endl;
	return 0;
}
```

---

### 题解 15：ABC 457 G 题解

- 作者：CDSuperDuo（UID 1605052）
- 发布时间：2026-05-10 13:18
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/lu7ul71k

个人难度（简到难）：ABDGCEF。

纪念第一次场切 G。

## 题目大意
数轴上有 $N$ 个苹果，第 $i$ 个苹果在时刻 $T_i$ 落在坐标 $X_i$。

你可以放置若干个机器人，每个机器人从时刻 $0$ 开始，可以在数轴上以速度不超过 $1$ 移动。机器人必须在恰好时刻 $T_i$ 位于坐标 $X_i$ 才能回收该苹果。

问：最少需要多少个机器人才能回收所有苹果？

## 解题思路
看到这里应该可以感觉到已经不难了。

我们可以考虑两个苹果 $i$ 和 $j$（这里假设 $T_i \le T_j$），能否被同一个机器人回收。

机器人从 $(T_i, X_i)$ 移动到 $(T_j, X_j)$，速度上限为 $1$，因此需要满足：

$$\lvert X_j - X_i \rvert \le T_j - T_i$$

设 $u = X - T$，$v = X + T$，则条件等价于：

$$u_j \le u_i \quad \text{且} \quad v_i \le v_j$$

证明过程如下：
- $X_j - X_i \le T_j - T_i \iff X_j - T_j \le X_i - T_i \iff u_j \le u_i$。
- $X_i - X_j \le T_j - T_i \iff X_i + T_i \le X_j + T_j \iff v_i \le v_j$。

这意味着：一个机器人能回收的苹果序列，按时间顺序对应 $u$ 不增、$v$ 不减。

因此我们可以将苹果按 $u$ 从小到大排序，若 $u$ 相同则 $v$ 从大到小排序。

此时问题就转化为了对 $v$ 序列求最长不下降子序列的长度，即为最小机器人数量。

## 代码步骤
1. 对每个苹果计算 $u=X-T$，$v=X+T$。
2. 按 $u$ 升序，$v$ 降序进行排序。
3. 对 $v$ 序列求最长不下降子序列长度。
4. 输出该长度。

时间复杂度：$O(N \log N)$。

## [AC Code](https://atcoder.jp/contests/abc457/submissions/75672306)

```cpp
#include<bits/stdc++.h>
#define int long long
#define PII pair<int,int>
#define fi first
#define se second
#define sz(arr,n) sort(arr+1,arr+n+1)
#define sf(arr,n) sort(arr+1,arr+n+1,greater<>())
#define endl '\n'
#define fout fflush(stdout)
//#define B break
#define C continue
using namespace std;
template<class T> bool chmax(T& a,T b){return a<b?a=b,1:0;}
template<class T> bool chmin(T& a,T b){return a>b?a=b,1:0;}
template<typename T>
void init_arr(T arr[],int n,T val){fill(arr,arr+n+1,val);}
int ksm(int x,int y,int mod)
{
    int ans=1;
    while(y)
    {
        if(y&1) ans=ans*x%mod;
        x=x*x%mod,y>>=1;
    }
    return ans;
}
const int N=3e5+10;
int n;
struct Node{
    int x,y;
}a[N];
bool cmp(Node A,Node B)
{
    if(A.x==B.x) return A.y>B.y;
    return A.x<B.x;
}
int d[N],k;
signed main()
{
    ios::sync_with_stdio(false);
    cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;i++)
    {
        int t,x;
        cin>>t>>x;
        a[i].x=x-t;
        a[i].y=x+t;
    }
    sort(a+1,a+n+1,cmp);
    for(int i=1;i<=n;i++)
    {
        int tgt=a[i].y,l=1,r=k,id=-1;
        while(l<=r)
        {
            int mid=(l+r)/2;
            if(d[mid]>=tgt) id=mid,r=mid-1;
            else l=mid+1;
        }
        if(id==-1) d[++k]=tgt;
        else d[id]=tgt;
    }
    cout<<k;
    return 0;
}
```
然后就这样 AC 了。

---

### 题解 16：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：FHY_patrickpp（UID 1287677）
- 发布时间：2026-05-10 12:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qpgkd01g

大意：给定 $N$ 个苹果，第 $i$ 个在时刻 $T_i$ 落到坐标 $X_i$。机器人从时刻 $0$ 启动，速度上限为 $1$，可任意放置。求收集所有苹果的最少机器人数。

将每个苹果看成二维点 $(u_i, v_i)$，其中 $u_i = T_i - X_i$，$v_i = T_i + X_i$。一个机器人按顺序收集一串苹果，对应点的序列在 $u$ 和 $v$ 上均单调不降。于是问题就变成了用最少的不降链覆盖所有点。

根据 Dilworth 定理可知，最少链覆盖数等于最长反链长度。可以用贪心维护链的末尾集合，按 $u$ 升序处理，对每个点的 $v$，找到链尾中第一个大于 $v$ 的并替换为 $v$；若不存在就新增一条链。最终集合大小就是答案。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=300005;
int n;
struct Pt{int u,v;}p[N];
signed main(){
    ios::sync_with_stdio(0);cin.tie(0);
    cin>>n;
    for(int i=1;i<=n;++i){
        int t,x;cin>>t>>x;
        p[i].u=t-x;p[i].v=t+x;
    }
    sort(p+1,p+n+1,[&](Pt a,Pt b){return a.u==b.u?a.v<b.v:a.u<b.u;});
    multiset<int> s;
    for(int i=1;i<=n;++i){
        auto it=s.upper_bound(p[i].v);
        if(it==s.begin()) s.insert(p[i].v);
        else{
            --it;
            s.erase(it);
            s.insert(p[i].v);
        }
    }
    cout<<s.size()<<'\n';
```

---

### 题解 17：题解：AT_abc457_g [ABC457G] Catch All Apples

- 作者：Damon_sun（UID 1343360）
- 发布时间：2026-05-10 22:49
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d2oidg9d

好简单的 $G$ 题。

## 题意

数轴上有 $N$ 个苹果，第 $i$ 个苹果在时刻 $T_i$ 落到坐标 $X_i$。你可以在数轴上任意位置放置机器人，每个机器人从时刻 $0$ 开始以不超过 $1$ 的速度移动。一个机器人只有在时刻 $T_i$ 时恰好在 $X_i$ 才能接住该苹果。求接住所有苹果最少需要多少个机器人。

## 思路

设一个机器人先接住苹果 $i$，再接住苹果 $j$。因为速度最大为 $1$，需要满足两个条件：

- $T_i \le T_j$
- $|X_i-X_j| \le T_j-T_i$

把绝对值拆开，得到：

$$
-(T_j-T_i) \le X_i-X_j \le T_j-T_i
$$

分别看两个不等式。

左边的不等式：
$$
X_i-X_j \le T_j-T_i
$$
移项：
$$
T_i+X_i \le T_j+X_j
$$

右边的不等式：
$$
X_j-X_i \le T_j-T_i
$$
移项：
$$
T_i-X_i \le T_j-X_j
$$
两边同乘 $-1$，不等号方向改变：
$$
X_i-T_i \ge X_j-T_j
$$

令 $U_i=T_i+X_i$，$V_i=X_i-T_i$，则机器人能先后接住 $i$ 和 $j$，当且仅当：

$$
U_i \le U_j \quad\text{且}\quad V_i \ge V_j
$$

也就是说，随着机器人不断接苹果，$U$ 值不会变小，$V$ 值不会变大。一个机器人接住的苹果序列，按接住的先后顺序，$U$ 是不降的，$V$ 是不增的。

把苹果按照 $U$ 从小到大排序，如果 $U$ 相同则按 $V$ 从大到小排序（这样保证同样 $U$ 的苹果不会被错误地分到同一个机器人里）。排序后，问题变为：

> 将排序后的 $V$ 序列划分成尽可能少的**非增子序列**，每个子序列对应一个机器人。

### 最少机器人数量怎么求？

考虑严格递增的 $V$ 子序列。如果两个苹果的 $V$ 值是递增的，即 $V_i < V_j$（且按排序后顺序 $i$ 在 $j$ 前），那么它们不可能被同一个机器人接住——因为同一个机器人内的 $V$ 必须不增。所以，最长严格递增子序列的长度 $L$ 就是需要机器人数量的**下界**：至少需要 $L$ 个机器人。

另一方面，我们可以用贪心方法恰好用 $L$ 个机器人覆盖所有苹果：

从左到右处理排序后的 $V$ 值，同时维护每个机器人最后接住的 $V$ 值（"末尾值"）。处理一个新苹果时，要找一个末尾值 $\ge$ 当前 $V$ 的机器人来接，为了尽量少开新机器人，选择末尾值**最小**的那个接上；如果没有满足条件的，就新开一个机器人。

这样维护下来，各个机器人的末尾值始终是**严格递增**的。实际上，这就是在做求最长严格递增子序列（LIS）长度的标准算法，维护的数组就是 `tt`。最终 `tt` 的长度就等于 $L$，也就是最少机器人数量。

## 算法流程

1. 读入每个苹果的 $T_i,X_i$，计算 $U_i=T_i+X_i$，$V_i=X_i-T_i$。
2. 将苹果按照 $U$ 升序排序，$U$ 相同时按 $V$ 降序排序。
3. 对排序后的 $V$ 序列求最长严格递增子序列长度，即为答案。

求 LIS 长度时，用一个 `tt` 数组，遍历 $V$：

- 二分查找 `tt` 中第一个 $\ge$ 当前 $V$ 的位置；
- 如果不存在（当前 $V$ 大于所有末尾值），则在 `tt` 末尾加入当前 $V$；
- 否则，用当前 $V$ 替换该位置的值。

`tt` 始终保持严格递增，其最终长度就是答案。

时间复杂度 $O(N\log N)$。

## AC代码

```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
int n,w[314514],u[314514],id[314514];
vector<int> tt;
bool cmp(int x,int y){
    if(u[x]!=u[y]) return u[x]<u[y];
    return w[x]>w[y];
}
signed main(){
    cin>>n;
    for(int i=1;i<=n;i++){
        int t,x;
        cin>>t>>x;
        u[i]=x+t;
        w[i]=x-t;
    }
    for(int i=1;i<=n;i++) id[i]=i;
    sort(id+1,id+n+1,cmp);
    for(int i=1;i<=n;i++){
        int it=lower_bound(tt.begin(),tt.end(),w[id[i]])-tt.begin();
        if(it==tt.size()){
        	tt.push_back(w[id[i]]);
		}
        else tt[it]=w[id[i]];
    }
    cout<<(int)tt.size()<<'\n';
    return 0;
}
//赛场上做了ABCDG （纯糖）
```

---

