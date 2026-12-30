# AT_arc207_b [ARC207B] Balanced Neighbors 2

- 难度：提高+/省选−（difficulty=5）
- 标签：构造, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc207_b

## 题目描述

给定一个整数 $N$。请判断是否存在一个有 $N$ 个顶点（编号为 $1$ 到 $N$）的简单连通无向图，满足以下条件，并给出一个符合条件的图（如果存在）。

- 存在一个整数 $X$，使得对于任意顶点 $v$，所有可以通过一次或两次边遍历从 $v$ 到达的其他顶点的编号之和都等于 $X$。

## 输入格式

输入从标准输入中读取，格式如下：

> $N$

## 输出格式

如果不存在符合条件的简单连通无向图，输出 `-1`。如果存在，第一行输出边数 $M$。接下来的 $M$ 行中，每行输出两个整数，表示一条边的两个端点的编号。

只要输出的图满足题目中的条件，即可被接受。

## 样例

### 样例输入 #1

```text
12
```

### 样例输出 #1

```text
24
1 2
2 3
3 1
1 4
4 5
5 1
2 6
6 8
8 2
3 7
7 9
9 3
4 6
6 10
10 4
5 7
7 11
11 5
8 9
9 12
12 8
10 11
11 12
12 10
```

### 样例输入 #2

```text
2
```

### 样例输出 #2

```text
-1
```

## 提示

### 样例解释 2

如果不存在满足条件的图，请输出 `-1`。

### 约束条件

- $2 \leq N \leq 200$
- 所有输入数据均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：ARC207B

- 作者：wusixuan（UID 1038826）
- 发布时间：2025-10-06 08:47
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/y776frrb

第一次打 ARC div1。终于也是能切题了呃呃呃。膜拜切穿 B 和 C 的金钩爷 @Infter。

样例具有一定提示性，还有就是翻译很误导人，要仔细看看题面。

因为笔者想要复现这个题的思考过程（尽管有些地方实在复现不出来），所以写的可能很废话，见谅。

# 构造

称从 $x$ 通过遍历一条边一次或两次可以到达的除 $x$ 以外的所有顶点的编号之和为 $x$ 的**优秀值**。

由于 $2$ 我们可以想到构造二分图。因为这样子从 $x$ 两步到达的点一定和 $x$ 同侧，而一步到达的点一定在 $x$ 的对面。这样问题会变得简单很多。不妨设 $[1,\lfloor \frac{n}{2} \rfloor]$ 为左部点，$[\lfloor \frac{n}{2} \rfloor+1,n]$ 为右部点。

考虑手玩一下样例。发现在样例中，对于每一个点 $x$ 都恰好有一个点 $y$ （$x \not = y$）使得 $x$ 不能在两步内到达 $y$。我们也考虑将这个特点融入到构造当中。这样点 $x$ 的优秀值就是 $1+2+\cdots+n-x-y$，其中 $x$ 仅不能走两步之内到达 $y$。而优秀值相同就等价于 $x+y$ 相同（设为 $k$）。

那么考虑 $k$ 大概取什么值，感性理解大概是取在 $n$ 左右的位置。我们可以在 $n$ 为偶数的时候取 $k=n+1$，$n$ 为奇数的时候取 $k=n$。这样就相当于每一个点都有一个对面的点不能连接。

画画就知道这大概是对的（本人太菜了不会证）。边数显然就是 $\lfloor \frac{n}{2} \rfloor \times (n-\lfloor \frac{n}{2} \rfloor-1)$ 条。

# 无解情况

然后就是对于 $n \le 5$ 就一定是无解的，笔者也不会证，轻喷/kel。

```cpp

#include <bits/stdc++.h>
using namespace std;
int n;

int main() {
	cin >> n;
	if (n <= 5) {
		cout << -1 << endl;
		return 0;
	}
	cout << (n / 2)*(n - n / 2 - 1) << endl;
	for (int i = 1; i <= n / 2; i++)
		for (int j = n / 2 + 1; j <= n; j++)
			if (i + j != n / 2 + n / 2 + 1)
				cout << i << " " << j << endl;
	return 0;
}
```

---

### 题解 2：题解：AT_arc207_b Balanced Neighbors 2

- 作者：WuMin4（UID 766913）
- 发布时间：2025-10-06 16:22
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/6d0g5g85

## 题意

构造一个 $n$ 个点的简单连通无向图，使得每个顶点能在两步之内到达的顶点编号（不包含自己）之和均相等。

## 思路

本题充分考察了瞪眼法的解题方法。

首先通过跑一遍样例输出可以发现对于 $n=12$，点 $1$ 可以到达除了 $12$ 的所有点，点 $2$ 可以到达除了 $11$ 的所有点，点 $3$ 可以到达除了 $10$ 的所有点，以此类推。

于是我们猜测，对于 $n$ 为偶数，我们构造的方案应该是能让点 $i$ 能到达除了点 $(n+1-i)$ 的所有点，这样可以保证每个点的编号和都为 $\frac{n(n+1)}{2}-(n+1)$。

如果你尝试从样例观察出更多性质（如观察出构造方法），那么恭喜你，样例确实有一定的构造方法，但是是有关 $n=\frac{k(k+1)}{2} \pod{k\ge 3}$ 的特殊解法，而通过~~提交后 WA 了~~我们可以知道对于大于一定范围的偶数 $n$ 应该是都有解的。我们需要考虑去构造通解。

首先我们需要求出有解的范围。通过朴素暴力（复杂度为 $2^{\frac{n(n+1)}{2}}$，可以跑到 $n=7$）或者手模可以发现对于 $n<6$ 都是无解的，而对于 $n=6$ 存在以下解：

![](https://cdn.luogu.com.cn/upload/image_hosting/ue0mj8e0.png)

对于 $n=7$ 存在以下解：

![](https://cdn.luogu.com.cn/upload/image_hosting/epsg1hfb.png)

其实通过这两个图已经可以观察出正解了。

先不考虑 $n$ 为奇数的情况。可以发现在 $n=6$ 中，点 $1$ 和 $6$ 可以看作中间隔了两层点，因此不能在两步以内到达。而 $2$ 和 $5$，$3$ 和 $4$ 之间没有连边，因此点 $i$ 最多只能通过两步到达本层的点或者另一边除了 $(n+i-1)$ 的点。

如果你还没有发现，可以再手模一个 $n=8$ 的情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/smbzikup.png)

发现了吧。同样的，点 $1$ 和 $8$ 之间隔了两层顶点，两层之间的点 $2,3,4$ 和 $5,6,7$ 之间没有 $i$ 和 $(n+1-i)$ 的连边。

因此，$n$ 为偶数的构造方法即为：

取出点 $1$ 和点 $n$，将点 $1$ 与 $2,3,\cdots,\frac{n}{2}$ 连边，将点 $n$ 与 $\frac{n}{2}+1,\frac{n}{2}+2,\cdots,n-1$ 连边，对于 $2,3,\cdots,\frac{n}{2}$ 和 $\frac{n}{2}+1,\frac{n}{2}+2,\cdots,n-1$ 之间将所有和不为 $n+1$ 的点连边。

如果你现在就交的话，你会发现你还是挂了恰好一半的点。通过以上构造我们可以发现奇数应该也是有通解的。接下来考虑 $n$ 为奇数的构造方法。

再来看这张 $n=7$ 的图：

![](https://cdn.luogu.com.cn/upload/image_hosting/epsg1hfb.png)

令 $n'=n-1$。可以发现，这种连边方式可以使得 $7$ 能到达所有点，并且不会改变原来不可达的关系。因此 $7$ 能到达的编号之和为 $\frac{n(n+1)}{2}-(n'+1)$（$n'+1$ 为 $7$ 自己的编号），而对于其他点，由于它们都能到达 $7$，所以它们不能到达的点仍然为 $n'+1-i$，即能到达的编号之和也为 $\frac{n(n+1)}{2}-(n'+1)$。

同样的，对于 $n=9$：

![](https://cdn.luogu.com.cn/upload/image_hosting/3rurv8jh.png)

因此，$n$ 为奇数的构造方法即为：

构造出 $n'=n-1$ 的偶数情况下的图，并将 $n$ 与 $1$ 和 $\frac{n'}{2}+1,\frac{n'}{2}+2,\cdots,n'-1$ 连边。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
vector<pair<int,int>> a;
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(),cout.tie();
	cin>>n;
	if(n<6){
		cout<<-1;
		return 0;
	}
	if(n%2==1){
		a.push_back({n,1});
		for(int i=n/2+1;i<=n-2;i++)
			a.push_back({n,i});
		n--;
	}
	for(int i=2;i<=n/2;i++)
		a.push_back({1,i});
	for(int i=n/2+1;i<=n-1;i++)
		a.push_back({i,n});
	for(int i=2;i<=n/2;i++)
		for(int j=n/2+1;j<=n-1;j++)
			if(i+j!=n+1) a.push_back({i,j});
	cout<<a.size()<<endl;
	for(pair<int,int> v:a) cout<<v.first<<" "<<v.second<<endl;
	return 0;
}
```

---

### 题解 3：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：Zhjyp_ran（UID 1814356）
- 发布时间：2026-12-09 19:27
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/eip4gl0d

# Balanced Neighbors 2 题解
对于这个题，我们不能被题面弄昏了。其实很简单。要从简思考。

## 题意分析
题目给定一个整数 $N$，我们要做的是判断，有没有存在一个有 $N$ 个顶点的简单连通无向图。与此同时，我们还要让这个图存在一个 $X$，使得对于任意的顶点通过一到两次遍历，从 $v$ 到达其他顶点编号之和都等于 $X$。   
欸，那聪明的你就要问了。你这不就是把题面说了一遍吗？对我们做题也没什么用啊？其实，我们可以通过题意推出：   
对于每个顶点 $v$，所有距离 $v$ 超过二的顶点，其中不包含 $v$ 自己，必须与 $v$ 的编号形成一种互补关系，从而保持总和稳定。   
形象地说，我们可以定义顶点 $v$ 距离大于二的只有一个点 $p_v$，而我们已知，所有数的编号和为：
$$sum=\frac{N(N+1)}{2}$$
与此同时，为满足有一个 $p_v$ 使得 $sum-p_v-v$ 为定值，那么显然，$p_v+v$ 是一个定值。那么问题来了，我们怎么构造这个定值呢？

## 构造
我们上面的目的是为了让每个点 $v$ 都有且仅有一个远点 $p_v$ 和他配对，达到定值目的。题目中其实有给出提示：要大于两步到达 $p_v$ 点。那么我们便可想到一种配对方式——镜像配对（也可以认为构造一棵二分树）。我们把整个数列分为 $L$ 和 $R$ 两部分，让 $L$ 和 $R$ 中的点关于中间点对称。令中间点为 $w$，则：
1. 对于 $N$ 为偶数，$N=2 \times w$，则其中每一对的和都为 $2 \times w+1$。
2. 对于 $N$ 为奇数，显然 $N=2 \times w+1$，同样，每一对的和还是为 $2 \times w+1$（对于这个，由于 $N$ 为奇数，那么最后会留下来一个，前面依旧两两配对。但我们会~~惊奇~~地发现：留下来的那个还是 $2 \times w+1$。所以我们以上的推导是正确的）。   
综上所述，我们就得到了这个 $v+p_v$ 的定值。那么我们的答案便呼之欲出：只要对于所有顶点距离小于等于二，都满足编号和为：
$$X=\frac{N(N+1)}{2}-2\times  w-1$$

## 特别注意
此题对于 $N \le 5$ 的时候，是无解的。当 $N=2$ 的时候，只有一条边，和一定不相等。当 $N=3$ 的时候，显然，对于链或者三角形，和也不同。等于四或者五的时候读者可以自行求证，也很好想，画个图就出来了。

## 完整代码
:::success[AC Code]
```cpp
#include <bits/stdc++.h>

using namespace std;
typedef long long ll;

void solve(){
    int n;
    cin>>n;

    if(n<=5){
        cout<<-1<<"\n";
        return;
    }

    int w=n/2;
    cout<<(ll)w*(n-w-1)<<"\n";

    for(int i=1;i<=w;i++){
        for(int j=w+1;j<=n;j++){
            if(i+j!=2*w+1){
                cout<<i<<" "<<j<<"\n";
            }
        }
    }
}

int main(){
    ios::sync_with_stdio(false);
    cin.tie(0);

    solve();
    
    return 0;
}
```
:::
完结撒花！！！

---

### 题解 4：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：stripe_python（UID 928879）
- 发布时间：2026-04-09 09:30
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9j3lvcds

> 对于无向简单连通图 $G=(V,E)$，记 $d(u,v)$ 为两点间距离，设
>
> $$
> f(u)=\sum_{0<d(u,v) \le 2} v
> $$
>
> 给定正整数 $n$，要求构造一个无向简单连通图 $G=(V,E)$，使得 $V=\{1,2,3,\cdots,n\}$ 且 $f(u)$ 全相等。给出构造或报告无解。
>
> $2 \le n \le 200$，2 秒，1024 MB。

手玩或者写一个 $O(2^{n(n+1)/2})$ 的暴力可以验证 $n \le 5$ 无解，而 $n=6,7$ 均有解。猜想 $n >5$ 一定有解。

观察样例，以 $3,4$ 为例，标记出其 $1$ 邻域和 $2$ 邻域：

![](https://cdn.luogu.com.cn/upload/image_hosting/rftcdcji.png)

![](https://cdn.luogu.com.cn/upload/image_hosting/hlglnkea.png)

还可以依次验证 $1 \sim 6$，得到如下构造：节点 $i$ 恰有 $n-i+1$ 一个点不可达。正确性容易说明。

考虑如何实现这个情况。以 $n=8$ 为例，构造一个二分图，左部点为 $1,3,5,7$，右部点为 $2,4,6,8$。除钦定不可达的点对外，左右部点都要连边。这样右部点除不可达点外，是左部点的 $1$ 邻域，所有左部点都是其 $2$ 邻域。

![](https://cdn.luogu.com.cn/upload/image_hosting/ezts1tca.png)

发现 $n$ 为偶数时可以套用这一构造。下面考虑 $n$ 为奇数的情况。

可以在上述基础上调整。观察搜出来的 $n=7$ 构造，可以得到这样一种调整：

![](https://cdn.luogu.com.cn/upload/image_hosting/8s1bi4ht.png)

首先，加入 $9$ 不会破坏 $f(1)\sim f(8)$ 全相等。

![](https://cdn.luogu.com.cn/upload/image_hosting/8slfq6nu.png)

同时，所有右部点为 $9$ 的 $1$ 邻域，左部点为 $9$ 的 $2$ 邻域，并且 $f(9)=36$，恰与 $f(1) \sim f(8)$ 相同。

$n \le 4$ 时上述方法构造的图不连通，$n=5$ 容易验证不可行。这也说明了 $n \le 5$ 时无解的猜想。

按照上述方法构造即可，复杂度 $O(n^2)$。

```cpp line-numbers
int n;
void _main() {
    cin >> n; int m = n / 2 * 2;
    if (n <= 5) return cout << -1, void();
    vector<pair<int, int>> e;
    for (int i = 1; i <= m; i += 2) {
        for (int j = 2; j <= m; j += 2) {
            if (i + j != m + 1) e.emplace_back(i, j);
        }
    }
    if (n & 1) for (int i = 2; i < n; i += 2) e.emplace_back(n, i);
    cout << e.size() << '\n';
    for (auto i : e) cout << i << '\n';
} 
```

---

### 题解 5：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：lkjzyd20（UID 661638）
- 发布时间：2025-10-09 20:12
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/lvkth435

你好吗？这题需要你用忍者的态度来观察呦。

首先你需要用手写的从前，来跨时代的发现 $< 6$ 的情况不可能存在。

接着你看甜甜的样例，当 $n\le 12$，$1$ 只不能到 $12$，$2$ 只不能到 $11$，$3$ 只不能到 $10$，ok 以此类推。

然后我们猜测对于 $n$ 是偶数的时候肯定有答案，答案应该是对于每个 $i$，都有 $i\to n+1-i$（但是它给我们玩了个黑色幽默，这只是特殊解）。

怎么了，这个样例明明就只有一点点，然后你从样例里啥也看不出了。。。（傻笑）

通过刚刚的猜测，我们可以注意到偶数当我们构造一个循环，对于 $i\to n-i+1$ 之间的有着开不了口的距离 $3$，其他点之间的距离为 $1$ 或 $2$。

因此，$n$ 为偶数的构造方法即为：

对于点 $i\in[1,\frac{n}{2}],j\in[\frac{n}{2}+1,n]$，将点 $i$ 与 $j$ 连边，当 $i+j\ne n+1$ 我们将点 $i\to j$。

如果你现在就交的话，你会发现说好的幸福呢？对不起，它给了让你安静的 Wa，你还是挂了恰好一半的点。

胡扯，我们追求完美主义，给我一首歌的时间，你就会想起其实还是有奇数解的，构造出 $n'=n-1$ 的偶数情况下的图，并将 $n$ 与 $1\sim \frac{n}{2}$ 连边。

```cpp
cin>>n;
if(n<6) cout<<"-1",exit(0);
int t=n>>1;
cout<<t*(t-1)+(n&1)*t<<'\n';
rep(i,1,t){
    rep(j,t+1,t+t){
        if(i+j!=t+t+1) cout<<i<<' '<<j<<'\n';
    }
    if(n&1) cout<<i<<' '<<n<<'\n';
}
```

---

### 题解 6：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：FS_NEO（UID 537654）
- 发布时间：2025-10-31 18:07
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ehnbghai

简单证明第一篇题解正确性。

***

重申构造：二分图，$[1,\lfloor \frac{n}{2} \rfloor ]$ 为左侧点集，其余为右侧。设 $k=n +[n \mod 2 ==0]$，连接左右标号和不为 $k$ 的所有点对。$n \le 5$ 时无解。

首先，由二分图性质得，点 $k-x$ 一定在 $x$ 对面。而边 $(x,k-x)$ 不连，故 $x$ 无法通过两次边转移走到 $k-x$。 $x$ 与对面 $\ge 2$ 个点有连边，于是第二次可达点就是对面可达点的可达点交集。故除了 $k-x$ 其余点都可以经过不超过 $2$ 条边走到。奇数需要简单考虑一下第 $n$ 个点。

```cpp
/*

		2025.10.31

  * Happy Zenith Noises *

*/
#include<bits/stdc++.h>
#define fi first
#define se second
#define pb push_back
#define RG register
using namespace std;
typedef pair<int,int>P;
typedef pair<int,P>PP;
typedef unordered_map<int,int>ump;
const int MAXN=1000005,mod=998244353,inf=0x3f3f3f3f;
int n,k;
vector<P>ans;
signed main(){
	ios::sync_with_stdio(0);cin.tie(0),cout.tie(0);
	cin>>n;
	if(n<=5){cout<<"-1";return 0;}
	k=n+(1-n%2);
	for(int i=1;i<=n/2;i++)for(int j=n/2+1;j<=n;j++)if(i+j!=k)ans.pb({i,j});
	cout<<ans.size()<<'\n';
	for(auto i:ans)cout<<i.fi<<' '<<i.se<<'\n';
	return 0;
}

```

---

### 题解 7：Ad-hoc 2

- 作者：fishsoup（UID 1277405）
- 发布时间：2026-12-17 10:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6jey1u8b

**本题难点**：

* 怎么镜像构造？？？

先令 $n$ 为偶数，首先显然你想要构造一个 $x$ 唯一走不到 $n-x+1$ 的图，怎么办？

因为走两步要走完全部点，一个自然的思路是二分图，每次走一定会先到 $R$ 再到 $L$。

不妨让 $L$ 为所有奇数，$R$ 为所有偶数，然后再让每个点向对面除了 $n-x+1$ 之外的所有点连边，这样就对了。

$n$ 为奇数，只要先构造出 $n-1$ 的，然后再将 $n$ 连向 $L$ 中所有点即可。

$n \le 5$ 无解。

::::success[code]
```
#include<bits/stdc++.h>
using namespace std;
int main()
{
	int n;
	scanf("%d",&n);
	if(n<=5) printf("-1"),exit(0);
	vector<array<int,2>> ans;
	if(n&1)
	{
		for(int i=1;i<=n/2;i++)
		{
			for(int j=n/2+1;j<=n-1;j++)
			{
				if(i+j!=n) ans.push_back({i,j});
			}
			ans.push_back({n,i});
		}
	}
	else
	{
		for(int i=1;i<=n/2;i++)
		{
			for(int j=n/2+1;j<=n;j++)
			{
				if(i+j!=n+1) ans.push_back({i,j});
			}
		}
	}
	printf("%d\n",ans.size());
	for(auto [a,b]:ans) printf("%d %d\n",a,b);
}
```
::::

---

### 题解 8：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：NanakoCodamorTulip（UID 803885）
- 发布时间：2026-06-23 19:34
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/xfe70aas

纪念一下自己第一次独立想出蓝色的 adhoc。\
本篇题解主要讲述我做这题的时候找规律过程。\
首先这题有个很恶心的地方在于，他的暴力是 $O(2^\frac{N(N+1)}{2}N^a)$ 的（$a$ 的大小取决于你的写法），这就意味着，你只能通过暴力获得 $N\le8$ 的信息，等你写完后你会进一步发现，$N\le5$ 都是无解的，此时手中有用的只有 $N=6,7,8$。\
但是没关系，尽管条件苛刻，还是要充分利用现有资源。

:::info[暴力程序]
```cpp
#include<bits/stdc++.h>
using namespace std;
int n;
int a[100],b[100],cnt;
bool lt[100][100],t[10];
int count(int x){
	for(int i=1;i<=n;i++)t[i]=false;
	for(int i=1;i<=n;i++){
		if(!lt[x][i])continue;
		t[i]=true;
		for(int j=1;j<=n;j++){
			if(lt[i][j])t[j]=true;
		}
	}
	t[x]=false;
	int ans=0;
	for(int i=1;i<=n;i++){
		if(t[i])ans+=i;
	}
	return ans;
}
void prt(int x){
	for(int i=1;i<=n;i++)t[i]=false;
	for(int i=1;i<=n;i++){
		if(!lt[x][i])continue;
		t[i]=true;
		for(int j=1;j<=n;j++){
			if(lt[i][j])t[j]=true;
		}
	}
	t[x]=false;
	for(int i=1;i<=n;i++){
		printf("%d ",t[i]);
	}
	putchar('\n');
}
int fa[10];
int find(int x){
	if(fa[x]==x)return x;
	return fa[x]=find(fa[x]);
}
void check(){
	for(int i=1;i<=n;i++)fa[i]=i;
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			if(lt[i][j])fa[find(i)]=find(j);
		}
	}
	for(int i=2;i<=n;i++){
		if(find(i)!=find(1))return;
	}
	int res=count(1);
	for(int i=2;i<=n;i++){
		if(count(i)!=res){
			return;
		}
	}
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			if(lt[i][j])printf("%d %d\n",i,j);
		}
	} 
	for(int i=1;i<=n;i++)prt(i);
	printf("%d\n",res);
	exit(0);
}
void dfs(int x){
	if(x==cnt+1){
		check();
		return;
	}
	dfs(x+1);
	lt[a[x]][b[x]]=true;
	lt[b[x]][a[x]]=true;
	dfs(x+1);
	lt[a[x]][b[x]]=false;
	lt[b[x]][a[x]]=false;
}
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=i+1;j<=n;j++){
			a[++cnt]=i,b[cnt]=j;
		}
	}
	dfs(1);
	return 0;
}
```
:::
:::info[$n=6$ 的答案]

```
1 4
1 5
2 4
2 6
3 5
3 6
0 1 1 1 1 0
1 0 1 1 0 1
1 1 0 0 1 1
1 1 0 0 1 1
1 0 1 1 0 1
0 1 1 1 1 0
14
```
:::

:::info[$n=7$ 的答案]

```
1 4
1 5
2 4
2 6
3 5
3 6
4 7
5 7
6 7
0 1 1 1 1 0 1
1 0 1 1 0 1 1
1 1 0 0 1 1 1
1 1 0 0 1 1 1
1 0 1 1 0 1 1
0 1 1 1 1 0 1
1 1 1 1 1 1 0
```
:::

:::info[$n=8$ 的答案]

```
1 5
1 6
1 7
2 5
2 6
2 8
3 5
3 7
3 8
4 6
4 7
4 8
0 1 1 1 1 1 1 0
1 0 1 1 1 1 0 1
1 1 0 1 1 0 1 1
1 1 1 0 0 1 1 1
1 1 1 0 0 1 1 1
1 1 0 1 1 0 1 1
1 0 1 1 1 1 0 1
0 1 1 1 1 1 1 0
27
```
:::

其中上面若干行是图，中间方阵表示第 $i$ 行通过两步内能到达的点，最后一个数字表示 $X$。\
这个方阵非常优美，即使眼瞎也能看出来奇数时点 $P$ 不与点 $N-P$ 两步可达，偶数时，点 $P$ 不与点 $N+1-P$ 两步可达。\
同时注意到当 $n=7$ 时，点 $7$ 有一个非常优美的性质，他能够两次到达所有点。\
这意味着，以点 $7$ 为根的 bfs 树深度为 $3$，进而我们绘制出这张图。\
![](https://cdn.luogu.com.cn/upload/image_hosting/wo1qlbna.png)
这张图巧妙地利用了图的性质，$4$ 不达 $3$，就连接底下所有点，$7$ 达 $4$ 到 $6$，完美实现了 $4$ 达除 $3$ 外的所有点，其他点同理。\
考虑其他 $N$ 为奇数的，发现都能这么构造，而正确性也是非常显然的。\
现在分析 $N$ 为偶数，发现，只要把最上面的点去掉，完全不影响中间点的互相可达性。\
因此这题就做完了。\
看了一眼题解区，差不多也是这种做法，主要看怎么看出来的了。

:::info[code]
比暴力还短。
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m;
signed main(){
	scanf("%d",&n);
	if(n<6)return 0*printf("-1");
	printf("%d\n",(n/2)*(n/2-1)+(n&1)*(n/2));
	for(int i=n/2+1;i<=n-(n&1);i++){
		if(n&1)printf("%d %d\n",n,i);
		for(int j=1;j<=n/2;j++){
			if(i+j!=n+(!(n&1)))printf("%d %d\n",i,j);
		}
	}
	return 0;
}
```

:::

---

### 题解 9：Balanced Neighbors 2

- 作者：chAsing_meteor（UID 1481347）
- 发布时间：2025-12-02 16:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8lg97gt0

首先考虑有什么元素，自然的，有边，有 $S_i$ 表示距离 $i$ 不超过 $2$ 的点集。

边有很多性质，不好处理，可以考虑的是，一条边 $(u,v)$ 可以使得 $u$ 可以花费两条边的代价到达 $v$ 通过一条边到达的点，同时 $v$ 需要一条边到达的点 $u$ 无法如此到达（先不考虑三元环）。

考虑 $S_i$，不妨让 $S_i=T_{i,1}\cup T_{i,2}$，显然的 $T_{i,2}$ 更加复杂，我们考虑先处理它。

不妨将 $T_{i,2}$ 的关键元素这么刻画：$x\to y\to z$，则我们发现，$T_{i,2}$ 相当于找到一个中转点 $y$，让两个距离 $y$ 为 $1$ 的点之间产生贡献。

比较自然的，我们将 $y$ 与 $x$ 和 $z$ 的边当作划分，此时我们发现，这个划分是双向的。

这个时候我们就要考虑构造了，我们需要让 $(\sum_{x\in S_i} x)=k$，由于 $S_i$ 是不包括 $i$ 号点的，而包括的点没什么限制，从特殊点入手，我们考虑继续构造一个点不被包括，而这个点需要满足 $i+z=p$，如果一个点被多次对应，由于对应是双向的，规模被扩大，不好，所以我们考虑建立一一对应，这个时候我们就要考虑 $n$ 是奇数了，不过我们先不管。

假设 $n$ 是偶数，由于是一一对应，而 $z=p-i$，此时我们发现，如果我们记一次变换 $f(x)=p-x$，则 $f(f(x))=f(p-x)=p-(p-x)=x$ 也就是说，对应过去的数一定会被唯一的对应回来，无需考虑如何使得对应唯一。

那么我们只要让 $f(x)$ 在定义域下的值域在 $[1,n]$ 即可，不难发现 $p=n+1$ 满足条件。

接着考虑 $n$ 是奇数，如果按照我们那么对应，一定会剩余一个数，三个选择，剩余 $\frac{n+1}{2}$，剩余 $1$，剩余 $n$，带入一下，求一下 $k$，你会发现如果剩余 $n$ 那么只要让别的点都在 $S_n$ 中即可。

至于如何排斥掉一个点，假设这个对应关系是 $(x,z)$，则我们只需要保证不存在 $y$ 使得同时存在 $(x,y)$ 和 $(z,y)$，图论建模不容易处理这个限制，同时建出来也会规模过大了（当然可以取消那些没什么必要的点）。

我们考虑 $T_{i,1}$ 和 $T_{i,2}$ 的关系，我们当然希望他们之间交集为空集（没有三元环），所以我们就可以将需要到达的 $n-2$ 个点平均分为两组（此时两个集合没有本质区别），自然的，$i$ 和 $n-i+1$ 是在不同的组。（保证问题数量尽可能小）

于是构造即可。

---

### 题解 10：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：songge888（UID 911013）
- 发布时间：2025-10-22 09:48
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/0n2ws5h0

### 题意

构造一个无向图 $G = (V, E)$，$\exists X$，使 $\forall v \in V$，均满足：

$$\sum_{u \in S_v} u = X$$

其中，$S_v=\{u\in V \mid 0<d(v,u) \leq 2\}$，$d(v,u)$ 表示顶点 $v$ 和 $u$ 在图 $G$ 中的最短路径距离。

### 思路

分类讨论奇数和偶数。

1. 偶数

   先以 $n=6$ 举例。

   考虑构造出一个完全图：

![](https://cdn.luogu.com.cn/upload/image_hosting/54yd28a8.png?x-oss-process=image/resize,m_pad,w_500,h_200,color_FFFFFF)


   

   令 $S$ 为编号和，$v_i$ 为每个点的答案，$v_i=S-i$（每个点都可以通过一步走到其他点）。

   发现 $v_i+v_{n-i+1}=2S-n-1$，是一个固定的值，只要保证 $v_i$ 和 $v_{n-i+1}$ 的值相同，所有的 $v_i$ 就相同，也就是要求在构造出来的图中，$i$ 和 $n-i+1$ 不能在两步之内联通即可。

   把点 $i$ 和点 $n-i+1$ 称为对应点。

   考虑构造一个二分图，$1,3,5,\dots,n-1$ 为左部点，$2,4,6,\dots,n$ 为右部点：

  ![](https://cdn.luogu.com.cn/upload/image_hosting/cndogbii.png?x-oss-process=image/resize,m_pad,w_500,h_250,color_FFFFFF)


   之后对每个左部点和右部点连边（对应点除外）：

![](https://cdn.luogu.com.cn/upload/image_hosting/2ju2rhyk.png?x-oss-process=image/resize,m_pad,w_500,h_250,color_FFFFFF)


   构造后发现，每个左部点都可以用一步到达所有右部点（对应点除外），右部点同理。所以每个点 $i$ 都可以在两步之内走到除对应点之外的所有点。

   此时 $v_i=S-n-1$。

   

2. 奇数

   在偶数的基础上拓展。

   以 $n=7$ 为例。

![](https://cdn.luogu.com.cn/upload/image_hosting/i7swjvw7.png?x-oss-process=image/resize,m_pad,w_500,h_300,color_FFFFFF)

   

   

   点 $1-6$ 已经按照偶数的规律排好，此时 $v_{1-6}=S-2n$，$v_7=0$，只要把 $7$ 向一侧的所有点连边，此时 $v_i=S-n$，满足题意。

![](https://cdn.luogu.com.cn/upload/image_hosting/spi5d0h7.png?x-oss-process=image/resize,m_pad,w_500,h_200,color_FFFFFF)

综上：偶数时将左部点连向所有不对应的右部点，奇数时多出的一个点向一侧的所有点连边即可。

时间复杂度：$O(n^2)$。

### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
#define bug cout<<"___songge888___"<<'\n';
using namespace std;
int n;
vector<pair<int,int> >ans;
signed main(){
    ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
    cin>>n;
    if(n<=5){
        cout<<-1;
    }
    else if(n%2==0){
        for(int i=1;i<=n/2;i++){
            for(int j=1;j<=n/2;j++){
                int x=i*2-1;
                int y=j*2;
                if(x+y==n+1){
                    continue;
                }
                ans.push_back({x,y});
                // cout<<x<<' '<<y<<'\n';
            }
        }
        cout<<ans.size()<<'\n';
        for(auto [x,y]:ans){
            cout<<x<<' '<<y<<'\n';
        }
    }
    else{
        n--;
        for(int i=1;i<=n/2;i++){
            for(int j=1;j<=n/2;j++){
                int x=i*2-1;
                int y=j*2;
                if(x+y==n+1){
                    continue;
                }
                ans.push_back({x,y});
                // cout<<x<<' '<<y<<'\n';
            }
        }
        for(int i=1;i<=n/2;i++){
            ans.push_back({i*2-1,n+1});
            // cout<<i<<' '<<n+1<<'\n';
        }
        cout<<ans.size()<<'\n';
        for(auto [x,y]:ans){
            cout<<x<<' '<<y<<'\n';
        }
    }
    return 0;
}
```

---

### 题解 11：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：SFlyAer（UID 489890）
- 发布时间：2025-10-09 10:20
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/weo1ngvr

考虑 $n\le 5$ 构造不出来。

查看样例，发现正好不可到达的点对为 $(1,n),(2,n-1),\cdots$。如果 $n$ 是偶数就这个样子构造。

具体的，有一个二分图。左边是 $1\sim n/2$，右边的是 $n/2+1\sim n$。对于 $i\le n/2$，给所有的 $j>n/2,i+j\neq n+1$ 连边。这样子是对的，因为所有连了边的右部点可以到达，所有左部点可以到达，没有连边的右部点至少要 $3$ 次（二分图！）所以是对的。

考虑 $n$ 是奇数：$1+(n-1)=n$，那么留下一个 $n$ 不能到达自己就好了。

---

### 题解 12：arc207b || [ARC207B] Balanced Neighbors 2

- 作者：AnllAn（UID 556545）
- 发布时间：2025-10-13 11:12
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5g9q0e58

本文是通过学习 [wusixuan](https://www.luogu.com.cn/article/y776frrb) 大佬题解后的产物，大佬讲的特别清晰orz！
## 思路
如果这个题想到可以转换为二分图，那就简单到几乎做完了。

具体地，通过手玩大样例可以得到一些启示：$1$ 和 $12$ 不能到，$2$ 和 $11$ 不能到，$3$ 和 $10$ 不能到，以此类推。可以猜得一个小结论：在 $n$ 为偶数时，点 $i$ 只不和 $n-i+1$ 到。还可以通过打表较小的样例得到启示：$n<6$ 的情况无解，$n=7$ 时，$7$ 可以到所有点，其余和 $n=6$ 时基本无异。

有了上述启示，再考虑构造二分图。令 $c=\lfloor \dfrac{n}{2} \rfloor$，那么左部点为 $1\sim c$，右部点为 $c+1\sim 2\times c$。容易想到，将两边没有被限制不到的点两两连线即可。而对于奇数情况，直接将 $n$ 与左部点的所有点都连接即可解决问题。

## 代码
```cpp
#include<iostream>
#define int long long
using namespace std;
const int N=1005;
int t,n,tot,anu[N],A[N];
void solve(){
	cin>>n;int c=n/2;tot=0;
	if(n<6) return void(cout<<"-1\n");
	tot=c*(c-1)+(2*c!=n?c:0);
	cout<<tot<<endl;tot=0;
	for(int i=1;i<=c;i++){
		for(int j=c+1;j<=2*c;j++){
			if(j==(2*c)-i+1) continue;
			cout<<i<<" "<<j<<endl;
		}
	}
	if(2*c!=n)
		for(int i=1;i<=c;i++) cout<<n<<" "<<i<<endl;
}
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);t=1;
	t=1;while(t--) solve();
	return 0;
}
```

---

### 题解 13：ARC207B 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-10-09 18:32
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/64fa0l9c

观察样例可以发现是对与偶数的 $n$，$i,n+1-i$ 两两不可达之外其余都可以。

爆搜可以发现 $n\le 5$ 无解。观察小情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/qnwi8hvo.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/vlfingwt.png)
![](https://cdn.luogu.com.cn/upload/image_hosting/nhumu6ib.png)

我的暴力只能打出 $n\le 8$ 的表。可以发现 $n=6$ 和 $n=8$ 都是可以劈开成两半的，而 $n=7$ 相比 $n=6$ 就是增加一个点和一半的点连。因此，类似的，可以得到 $n=9$ 的方案。

![](https://cdn.luogu.com.cn/upload/image_hosting/ma0k8leu.png)

发现 $n=6$ 的这种形态不好拓展，考虑拓展 $n=8$ 的形态，两边都连成一个环。赛时想连成偶环，考虑构造 $n=12$，类似分成两半，对半连：

![](https://cdn.luogu.com.cn/upload/image_hosting/g6o9d8f2.png)

发现这样不够，因为 $1$ 和有些点距离没有 $\le 2$，比如 $8$ 号点。而 $3$ 不能直接和 $1$ 连的原因是 $1$ 连了和 $3$ 号点不可达到的点 $10$。为了解决这个问题，需要把 $1$ 和 $8$ 连。

这样如果连下去还是有问题，考虑对于每一个环，间隔奇数的直接相连；间隔偶数的连到对面的点，注意方向要对，比如距离为 $2$ 的时候，$1$ 应当和 $3$ 相对的 $8$ 连，而不是和 $5$ 相对的 $12$ 连。

![](https://cdn.luogu.com.cn/upload/image_hosting/gr50wau1.png)

至此解决 $4\mid n$ 的情况。

其余情况可以调整，这个图太乱了，就从 $n=8$ 调整吧。

$n=9$，增加一个点，和一侧点连边。

![](https://cdn.luogu.com.cn/upload/image_hosting/7efeewpl.png)

$n=10$，增加一对点，放在两侧（由 $n=6$ 的方式启发）。

![](https://cdn.luogu.com.cn/upload/image_hosting/7u3qm92l.png)

$n=11$，在增加一对点的基础上，再加一个点。和上面的环和下面新增的点连。

![](https://cdn.luogu.com.cn/upload/image_hosting/z68ctqjc.png)

感觉还是挺难的。

```cpp
#include <bits/stdc++.h>
#define pii pair<int, int>
using namespace std;
const int N = 205;
int n, m, u, v, par[N], rpar[N];
bool vis[N][N];
inline void addedge(int x, int y) {
    vis[x][y] = vis[y][x] = true;
}
vector<int> v1, v2;
int main() {
    freopen("data.in", "r", stdin);
    freopen("code.out", "w", stdout);
    scanf("%d", &n);
    if(n <= 5) {puts("-1"), exit(0);}
    if(n == 6) {
        printf("6\n1 4\n2 4\n2 6\n1 5\n5 3\n3 6\n");
        exit(0);
    }
    if(n == 7) {
        printf("9\n1 4\n2 4\n2 6\n1 5\n5 3\n3 6\n1 7\n2 7\n3 7\n");
        exit(0);
    }
    if(n % 4 <= 1) {
        for(int i = 1; i <= n / 2; i++) {
            v1.emplace_back(i), v2.emplace_back(i + n / 2);
        }
    }
    else {
        for(int i = 2; i <= n / 2; i++) {
            v1.emplace_back(i), v2.emplace_back(i + n / 2 - 1);
        }
    }
    for(int o : v1) cerr << o << ' ';cerr << '\n';
    for(int o : v2) cerr << o << ' ';cerr << '\n';
    int nn = n;
    n = v1.size();
    assert(~n & 1);
    auto make_circle = [&](vector<int>&vc) {
        for(int i = 0; i < n; i++) {
            addedge(vc[i], vc[(i + 1) % n]);
        }
    };
    auto print = [&]() {
        m = 0;
        for(int i = 1; i <= nn; i++) for(int j = i + 1; j <= nn; j++) if(vis[i][j]) m++;
        printf("%d\n", m);
        for(int i = 1; i <= nn; i++) for(int j = i + 1; j <= nn; j++) if(vis[i][j]) printf("%d %d\n", i, j);
    };
    make_circle(v1);
    make_circle(v2);
    // print(), exit(0);
    for(int i = 0, j = 2; i < n; i++, j = (j + 1) % n) {
        par[i] = n - j - 1, rpar[j] = i;
        // cerr << i << ' ' << n - j - 1 << ' ' << v1[i] << ' ' << v2[n - j - 1] << '\n';
        addedge(v1[i], v2[n - j - 1]);
    }
    // print(), exit(0);
    auto new_edges = [&](vector<int>& vc) {
        for(int d = 3; d < n - 1; d += 2) {
            for(int i = 0; i < n; i++) {
                addedge(vc[i], vc[(i + d) % n]);
            }
        }
    };
    new_edges(v1), new_edges(v2);
    // print(), exit(0);
    // print(), exit(0);
    if(n > 4) {
        for(int d = 2; d < n - 2; d += 2) for(int i = 0, j = par[d]; i < n; i++, j = (j + n - 1) % n) {
            // cerr << i << ' ' << j << ' ' << v1[i] << ' ' << v2[j] << '\n';
            addedge(v1[i], v2[j]);
        }
    }
    if(nn % 4 == 1) {
        for(int i = 1; i <= nn / 2; i++) addedge(nn, i);
    }
    if(nn % 4 == 2) {
        for(int i = 2; i <= nn / 2; i++) {
            addedge(1, i);
            addedge(nn, nn - i + 1);
        }
    }
    if(nn % 4 == 3) {
        for(int i = 2; i <= nn / 2; i++) {
            addedge(1, i);
            addedge(nn - 1, nn - i);
        }
        addedge(1, nn);
        for(int i = nn / 2 + 1; i < nn - 1; i++) addedge(i, nn);
    }
    print();
    return 0;
}
```

---

### 题解 14：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：Halberd_Cease（UID 441247）
- 发布时间：2025-10-08 21:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/5jnbof9g

提供一种不同于题解的垃圾恶臭做法。

声明：本做法在 $6,7,12,13$ 这几组数据时失效，需要特判。但是非常幸运，$n\le 7$ 的做法可以暴搜出来，$n=12$ 的做法样例给出，$n=13$ 数据没有……

第一步还是考虑 $1$ 不和 $n$ 连接，$2$ 不和 $n-1$ 连接以此类推，如果 $n$ 为奇数，就使得 $n$ 和所有数连接，然后 $n\gets n-1$。容易证明能达到这种情况答案就是对的。

以下仅考虑 $n$ 为偶数的情况。

然后我就开始错，我先将图分层，分成 $1\sim \frac 2n$ 和 $\frac2n+1\sim n$，将两层图分别连接成环，两层环中不能连接（指以 $\le 2$ 条边直接连接）的点放在对应位置，如图所示：

![](https://cdn.luogu.com.cn/upload/image_hosting/0gi1177n.png)

然后要使 $1$ 不能和 $8$ 两步连接，则 $1$ 不能直连 $7$ 和 $5$，$8$ 不能直连 $2$ 和 $4$，一个点不能连接其在另一个环上的对应点和这个对应点左右两边的点。以此类推把这些不能连接的抠出来，然后连接剩下两层图之间的所有边。

$n$ 为奇数的情况，我们考虑让 $n$ 和所有点两步连通。不难发现 $n$ 连接 $1\sim \lfloor \frac2n \rfloor$ 是一个选择。

为什么某些情况会失效？$n=6$ 时，两个环不连通。$n=12$ 时，在第一个环上，$1$ 和 $4$ 不能两步连通。此外 $n\ge 14$ 的时候，从一个点出发可以跳到对面环的一个点再跳回来，所以只有 $n=6,12$ 及其对应奇数情况我的做法失效。

考虑补丁，$n=6,7$ 直接暴力。$n=12$ 参考样例。$n=13$ 考虑扩展样例。观察发现样例同样遵循 $1$ 不两步连接 $n$，$2$ 不两步连接 $n-1$，于是猜测可以直接 $13$ 连接某 $\frac 2n$ 个点。限制是 $13$ 不能同时连接对立的点。于是只有 $2^6=64$ 种可能的方案。写一个 checker 然后手玩，发现 $13$ 连接 $1,2,3,4,7,8$ 是一种正确的方案。

然后你就写完了。

代码丑陋，仅供参考。

[submission](https://atcoder.jp/contests/arc207/submissions/69968058)

---

### 题解 15：题解：AT_arc207_b [ARC207B] Balanced Neighbors 2

- 作者：沉石鱼惊旋（UID 516346）
- 发布时间：2025-10-07 21:59
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/hdr92ra8

偶数有个显然构造，就是 $[1,n/2]$ 和 $[n/2+1,n]$ 连边，但是 $i+j=n+1$ 的不连。显然一个点能到的点编号之和是 $n(n+1)/2-(n+1)$。

~~奇数先猜无解，提交发现 WA 了。~~

写个 $2^{n(n-1)/2}$ 的搜子跑一下 $n=7$，结果构造是 $[1,\lfloor n/2\rfloor]$ 和 $[\lfloor n/2\rfloor+1,n]$ 连边，然后 $i+j=n$ 的不连。

于是成功通过。

---

