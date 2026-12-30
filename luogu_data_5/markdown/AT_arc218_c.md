# AT_arc218_c [ARC218C] Amidakuji

- 难度：提高+/省选−（difficulty=5）
- 标签：构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc218_c

## 题目描述

> 尽可能使用最少种类的阶梯抽签进行组合，使得可以产生所有排列。

这是一个 **交互题**（你的程序与评测机程序通过输入输出进行交互）。

给定一个正整数 $N$。

你可以选择任意正整数 $m$，并输出 $m$ 个 $(1,2,\dots,N)$ 的排列。记第 $i$ 个排列为 $P_i=(P_{i,1},P_{i,2},\dots,P_{i,N})$。

随后，会给你一个排列 $Q=(Q_1,Q_2,\dots,Q_N)$。你需要输出一个正整数序列 $A=(A_1,A_2,\dots,A_k)$，满足以下所有条件：

- $0 \le k \le 2N^2$
- $A$ 的所有元素都在 $1$ 到 $m$ 之间。
- 从初始序列 $R=(1,2,\dots,N)$ 出发，依次对 $i=1,2,\dots,k$ 进行如下操作后，能够令 $R=Q$。
- 令 $p = P_{A_i}$。对于每个 $j=1,2,\dots,N$，将 $R_j$ 同时替换为 $R_{p_j}$。

**令 $m_{\min}$ 表示无论 $Q$ 如何都可以求解上述问题的 $m$ 的最小取值。你的输出 $m$ 必须等于 $m_{\min}$。**

更准确地说，对于排列序列 $P=(P_1,P_2,\dots,P_m)$，如果满足下列条件，则称 $P$ 为一个**优秀排列序列**：  
- 对任意排列 $Q=(Q_1,Q_2,\dots,Q_N)$，都存在一个正整数序列 $A=(A_1,A_2,\dots,A_k)$，满足：
    - $0 \le k \le 2N^2$
    - $A$ 的所有元素都在 $1$ 到 $m$ 之间。
    - 从 $R=(1,2,\dots,N)$ 出发，依次对 $i=1,2,\dots,k$ 进行如下操作后，能够令 $R=Q$。
        - 令 $p = P_{A_i}$。对于每个 $j=1,2,\dots,N$，同时将 $R_j$ 替换为 $R_{p_j}$。

题目保证至少存在一个**优秀排列序列**，因此**优秀排列序列**的最小长度 $m_{\min}$ 是确定的。你输出的 $m$ 必须等于 $m_{\min}$。
注意，你输出的 $P$ 并不一定需要是一个**优秀排列序列**。只要你能对每个给定的 $Q$ 输出满足要求的 $A$，你的提交就会被判定为正确。

## 输入格式

无

## 输出格式

无

## 提示

### 输入输出说明

这是一个**交互题**（你的程序与评测机通过输入输出交互）。

首先，评测机会让你输入一个正整数 $N$，格式如下：

> $N$

接着，你需要输出你选择的正整数 $m$ 以及 $m$ 个 $(1,2,\dots,N)$ 的排列，每行一个排列，共 $m+1$ 行。每个排列的第 $j$ 个元素为 $P_{i,j}$。注意每次输出后都要输出换行符。

> $m$
> $P_{1,1}\ P_{1,2}\ \dots\ P_{1,N}$
> $P_{2,1}\ P_{2,2}\ \dots\ P_{2,N}$
> $\vdots$
> $P_{m,1}\ P_{m,2}\ \dots\ P_{m,N}$

需满足以下条件：

- $m \le 1000$
- $(P_{i,1},P_{i,2},\dots,P_{i,N})$ 是 $(1,2,\dots,N)$ 的一个排列。

如果你输出的 $P$ 不满足上述条件，评测机会输出 `-1`。此时你的提交将被判为错误，评测机会终止，你的程序也应立即终止。

然后，评测机会输出一个排列 $Q=(Q_1,Q_2,\dots,Q_N)$，格式如下：

> $Q_1\ Q_2\ \dots\ Q_N$

你需要输出一个整数序列 $A=(A_1,A_2,\dots,A_k)$，格式如下。请务必在最后输出换行。

> $k\ A_1\ A_2\ \dots\ A_k$

你的输出仅当同时满足以下条件时，才会被判为正确：

- $m = m_{\min}$
- $0 \le k \le 2N^2$
- $A$ 的所有元素都在 $1$ 到 $m$ 之间
- 从 $R=(1,2,\dots,N)$ 出发，依次对 $i=1,2,\dots,k$ 做指定操作后 $R=Q$
- 每步令 $p = P_{A_i}$。对于每个 $j = 1,2, \dots, N$，同时令 $R_j = R_{p_j}$

### 注意事项

- **每次输出后都需要输出换行，并立即 flush 标准输出，否则可能会被判为 TLE。**
- **如果接收到 `-1`，请立即终止程序，否则结果将不可预知。**
- 输出完你的答案后请立即终止程序，否则评测结论不可预知。
- 不要输出多余的换行符，否则会被判为格式错误。
- 本题的评测机是非自适应的，每次交互前已提前确定 $Q$。

### 样例输入输出

以下为 $N=3, Q=(2,3,1)$ 的一组交互样例。

输入  
`3`  
输出  
`2`  
`2 1 3`  
`3 2 1`  
输入  
`2 3 1`  
输出  
`2 2 1`  
此时 $A=(2,1)$ 满足条件。$R$ 变化为 $(1,2,3) \rightarrow (3,2,1) \rightarrow (2,3,1)$，即与 $Q$ 一致。  
对于 $N=3$ 有 $m_{\min}=2$，且你输出的 $m$ 满足要求，因此输出正确。
请务必将 $k$ 也输出在同一行。

### 数据范围

- $3 \le N \le 500$
- $Q$ 是 $(1,2,\dots,N)$ 的一个排列
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 14 篇，已抓取 14 篇）

### 题解 1：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-05-04 12:46
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/ogrcfnka

[忍俊不禁](https://www.luogu.com.cn/article/osjk72b8)。

---

结论：$m=2$。

构造：一个排列让环首尾相接，一个排列进行邻位交换，于是可以把交换位置旋转到目标位置进行冒泡，操作次数恰好 $2n^2$。

为啥 $m\ne1$？

当 $m=1$ 的时候显然可以剖成若干个环，但是你无法预测是否可以把 $a$ 序列划分成指定的环的样子，于是完全不可做。

```cpp
inline void solve(){
    int n;
    cin>>n;
    cout<<"2"<<endl;
    for(int i=1;i<n;i++)
    cout<<i+1<<' ';
    cout<<1<<endl;
    cout<<"2 1 ";
    for(int i=3;i<=n;i++)
    cout<<i<<' ';
    cout<<endl;
    for(int i=1;i<=n;i++)
    cin>>a[i],f[a[i]]=i;
    for(int i=1;i<=n;i++)
    p[i]=i;
    vector<int>ret;
    for(int flc=n;flc;flc--){
        for(int i=1;i<n;i++){
            if(p[i]==a[flc]&&i!=flc)
            ret.push_back(2),swap(p[i],p[i+1]);
            ret.push_back(1);
        }
        ret.push_back(1);
    }
    cout<<ret.size()<<' ';
    for(int i:ret)cout<<i<<' ';
    cout<<endl;
}
//「那是因为……」
// 原本低着头的提亚忒，忽然像下了什么决心似的用力抬起脸庞。

//「因为学姊就是那样做的啊。」
```

---

### 题解 2：ARC218C

- 作者：Register_int（UID 406941）
- 发布时间：2026-05-03 22:13
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/kxc8n53q

搞笑来的。

题意翻译成人话就是，你要构造 $m$ 个长度为 $n$ 的置换使得其能将任意长度为 $n$ 的排列排序。

首先不可能只用一个置换，因为 $\ge 3$ 的置换群不是循环群。然后你发现冒泡排序只需要两个置换：交换 $(1,2)$，循环移位一格。做完了。

```cpp
#include <bits/stdc++.h>

using namespace std;

typedef long long ll;

const int MAXN = 5e2 + 10;

int n, a[MAXN]; vector<int> ans;

int main() {
	cin >> n;
	cout << 2 << endl << "2 1";
	for (int i = 3; i <= n; i++) cout << " " << i; cout << endl;
	for (int i = 2; i <= n; i++) cout << i << " "; cout << 1 << endl;
	for (int i = 1, x; i <= n; i++) cin >> x, a[x] = i;
	for (int i = 1; i <= n; i++) {
		for (int j = 1; j < n; j++) {
			if (a[j] > a[j + 1]) ans.emplace_back(1), swap(a[j], a[j + 1]);
			ans.emplace_back(2);
		}
		ans.emplace_back(2);
	}
	cout << ans.size();
	for (int x : ans) cout << " " << x; cout << endl; 
}
```

---

### 题解 3：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：stripe_python（UID 928879）
- 发布时间：2026-05-04 14:21
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/q0d932tz

被诈骗了，掉了 40 分，彻底怒了。

> 给出 $n$，你需要构造 $m$ 个置换，使得对于任意 $1 \sim n$ 的排列 $p_i$，选择 $\le 2n^2$ 个置换并应用后可以将其升序排序。要求 $m$ 取到精确下界。
>
> 采用交互方式提交。$3 \le n \le 500$，2 秒，1024 MB。

我们断言 $m=2$。

构造置换 $(2,3,\cdots,n,1)$ 和 $(2,1,3,4,\cdots,n)$，前者用于循环移位，后者用于交换 $p_1,p_2$。

模拟冒泡排序的过程，不断循环移位，如果 $(1,2)$ 是逆序对就交换，那么操作次数不会超过 $1.5n^2$。

好像我实现是 $O(n^3)$ 的，反正能过。

```cpp line-numbers
const int N = 505;
int n, a[N], p[N], x[N];

void _main() {
    cin >> n;
    cout << 2 << '\n';
    for (int i = 2; i <= n; i++) cout << i << ' ';
    cout << 1 << '\n' << "2 1 ";
    for (int i = 3; i <= n; i++) cout << i << ' ';
    cout << endl;
    for (int i = 1; i <= n; i++) cin >> a[i], p[a[i]] = i;
    iota(x + 1, x + n + 1, 1);
    vector<int> vec;
    #define OP(x) vec.emplace_back(x)
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j < n; j++) {
            if (p[x[1]] > p[x[2]]) OP(2), swap(x[1], x[2]);
            OP(1), rotate(x + 1, x + 2, x + n + 1);
        }
        OP(1), rotate(x + 1, x + 2, x + n + 1);
    }
    cout << vec.size() << ' ';
    for (int i : vec) cout << i << ' ';
    cout << endl;
} 
```

---

### 题解 4：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2026-05-04 10:48
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d5bbulyt

诈骗题。首先必须注意到 $n\ge 3$ 时，$m_{\min}$ 恰为 $2$。

$m_{\min} \ne 1$ 容易感性理解，毕竟 $n\in[3,5]$ 都做不到，但疑似证明并不严谨。严谨点的证明是考虑题设条件下若只有 $1$ 个置换排列，则一定被困在固定的置换环上。若要生成所有排列，首先应在同一个置换环上（连通），但这样只能生成 $n-1$ 个新排列，矛盾！

接下来考虑 $m=2$ 时的构造。显然任意排列均可通过一个排列交换相邻元素（冒泡）得到，于是我们据此想出一种构造，分别是一个循环移位、一个前两个元素互换其他不变，即 $2,3,\dots,n,1$ 和 $2,1,3,\dots,n$。考虑次数限制 $2n^2$，$O(n^2)$ 的相邻交换很难不让我们想到冒泡排序，我们钦定目标排列为新的序关系对初始排列模拟冒泡排序即可。众所周知冒泡排序最坏次数 $\frac {n(n-1)}2$，相邻冒泡间需循环移位一次，共需约 $n(n-1)$ 次，所以不同轮间 $n$ 次循环移位是可以接受的，于是本题就做完了。

---

### 题解 5：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：xuan_never（UID 1017253）
- 发布时间：2026-05-04 10:43
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/01uvty68

## 题意
对于 $N$ 构造 $m$ 个 $N$ 的排列 $P$（$P$ 表示这些排列的序列），使得对于任意 $N$ 的排列 $Q$，都能由排列 $R=(1,2,\dots,N)$ 通过不超过 $2N^2$ 次操作变为 $Q$，一次操作为：选定 $i$，对于每个 $j$ 同时将 $R_j$ 替换为 $R_{P_{i_j}}$。要求最小化 $m$。

## 思路
不妨倒过来做，将 $Q$ 变成 $R$，即将 $Q$ 排序。

一种必然可行的构造是将所有使相邻两个数交换的排列都放出来，然后同冒泡排序做，但 $m=n-1$，明显不优。

考虑能否只用一个“交换相邻两个数”，然后每次做循环左/右移，将要交换的位置转过去进行交换。

这也是必然可行的，并且 $m=2$，可以确定是最优的（$N\ge3$）。

## 做法
$N\le500$，意味着我们不太需要 DS 来进行维护，所以实现自然是丰富的，不过听说一些劣质实现会达到 $3N^2$，我大受震撼。

设计一个交换第一位和第二位的排列 $(2,1,3,4,\dots,N)$ 和一个循环右移的排列 $(N,1,2,\dots,N-1)$（在倒着做中为对 $Q$ 循环左移）。

不妨维护一个指针表示当前操作后的数组第一位，每次如果第一位与第二位形成逆序对就做交换，然后左移，重复，当第一位为 $1$ 时就遍历整个数组检查是否完成。

但其实这样是有问题的，见样例：$(2,3,1),(3,1,2),(1,3,2),(3,2,1),(2,3,1)\dots$。  
出现错误的原因是会一直与 $1$ 交换导致混乱，所以我们钦定 $1$ 不能被作为第二位进行交换。  
于是就正常了：$(2,3,1),(3,1,2),(1,2,3)$。

分析这样做的次数：排序最多进行 $\frac{N(N-1)}2$ 次交换，而左移最多 $N^2$ 次（参考冒泡排序），所以最坏总次数为 $\frac{N(N-1)}2+N^2<2N^2$。

值得一提的是，这样做的时间复杂度像是 $\mathcal O(N^3)$ 的，事实上我们只在左移前第一位为 $1$ 时进行一次 $\mathcal O(N)$ 的检查，所以总时间复杂度为 $\mathcal O(N^2)$。

[参考实现](https://atcoder.jp/contests/arc218/submissions/75487886)。

---

### 题解 6：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：yinpeichu2021（UID 557463）
- 发布时间：2026-05-21 21:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/j6zghrgb

## 前言

这是一种与题解区做法差别不大的做法，但是将操作序列长度上界卡到了 $<n^2$。

## 题解

首先我们将操作序列翻转，此时操作序列相当于从 $Q$ 出发，每次使 $Q_j\to Q'_{p_j}$，目标是让 $Q$ 形成升序。

连边 $j\to p_j$，那么就会形成若干组连锁操作的环。此时我们可以想到钦定一个点为存储点，用来临时存储我们需要移动的数。令其中一个置换让剩下的数形成一个环，另一个置换形成二元环沟通存储点和环，即两置换分别为 $(1,3,4,\cdots,n,2),(2,1,3,4,\cdots,n)$。由于一个置换是不行的，所以这种方案可以取到 $m$ 的下界。

我们考虑如何做。首先如果 $Q_1=2$，那么需要将 $2$ 换到环中。然后我们对于每一个 $i=3\sim n$ 依次处理：如果 $Q_1\ne i$，那么就轮换（即进行若干次操作一）直到 $Q_2=i$ 进行操作二；接着轮换直到 $Q_n=i-1$ 进行操作二。最终，我们将后面环的相对顺序复原完毕，还需要轮换若干次将其位置复原。时间复杂度 $\mathcal O(n^3)$。

接下来证明操作序列长度的上界。对于中间依次处理的部分，若 $i\ne 3$，那么 $i-1$ 处理完时 $Q_2=i-1$，而处理 $i$ 后需要 $Q_n=i-1$，那么就会轮换 $n-2$ 次，而至多进行 $2$ 次操作二，所以这一部分至多 $(n-3)(n-2+2)=n^2-3n$ 次操作。若 $i=3$，由于初始 $Q_2$ 不一定等于 $2$，可以证明会操作 $\le 2n-3$ 次，且当初始时 $Q_3=3,Q_4=2$ 时取等。最终的轮换必定进行 $n-2$ 次。所以总次数 $k\le n^2-3n+2n-3+n-2=n^2-5<n^2$。

## 代码

```cpp
#include<bits/stdc++.h>
#define eps 1e-6
#define inf 0x3f3f3f3f
#define INF 0x3f3f3f3f3f3f3f3f
using namespace std;
mt19937_64 rng(chrono::steady_clock::now().time_since_epoch().count());
typedef long long LL;
typedef long double LD;
typedef unsigned long long ULL;
typedef pair<int,int> pii;
#define fi first
#define se second
#define MOD 998244353
#define MAXN 300005
signed main(){
	int n;cin>>n;
	vector<int>a1(n+1,0),a2(n+1,0);
	a1[1]=1; for(int i=2;i<=n;i++)a1[i]=i+1<=n?i+1:2;// loop
	a2[1]=2,a2[2]=1; for(int i=3;i<=n;i++)a2[i]=i;   // swap
	cout<<2<<endl;
	for(int i=1;i<=n;i++)cout<<a1[i]<<' ';cout<<endl;
	for(int i=1;i<=n;i++)cout<<a2[i]<<' ';cout<<endl;
	vector<int>Q(n+1),ans;
	for(int i=1;i<=n;i++)cin>>Q[i];
	auto op1=[&]()->void{for(int i=n;i>=3;i--)swap(Q[i],Q[i-1]);};
	auto op2=[&]()->void{swap(Q[1],Q[2]);};
	if(Q[1]==2)ans.push_back(2),op2();
	for(int i=3;i<=n;i++){
		if(Q[1]!=i){
			while(Q[2]!=i)ans.push_back(1),op1();
			ans.push_back(2),op2();
		}
		while(Q[n]!=i-1)ans.push_back(1),op1();
		ans.push_back(2),op2();
	}
	assert(Q[1]==1);
	while(Q[2]!=2)ans.push_back(1),op1();
	reverse(ans.begin(),ans.end());
	cout<<ans.size()<<' ';
	for(int x:ans)cout<<x<<' ';cout<<endl;
	
	return 0;
}
```

---

### 题解 7：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：Ado_qwq（UID 2122762）
- 发布时间：2026-05-04 20:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qux3hdl3

[$\text{Link}$](https://www.luogu.com.cn/problem/AT_arc218_c)
## 思路
$m_{min}=1$ 显然不可行，可以暴力验证。

尝试构造 $m_{min}=2$。

考虑冒泡排序，我们需要的是交换任意相邻两项的能力。

构造下面两个数列：
$$
2,3,4,5,6,7,...,n-1,n,1\\
2,1,3,4,5,6,...,n-2,n-1,n
$$

类似冒泡，如果最前面两个数的位置关系和目标序列中那两个数的位置关系不一样，就交换它们，直到整个序列合法。这样你具有交换任意相邻点对的能力，所以一定能把正确的序列换出来。

时间复杂度 $O(n^2)$。

## Code
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
using namespace std;
const int N=505;
int n,p[N],pos[N];
signed main(){
	cin>>n;
	cout<<"2\n";
	for(int i=1;i<n;++i)cout<<i+1<<" ";
	cout<<"1\n";
	cout<<"2 1 ";
	for(int i=3;i<=n;++i)cout<<i<<" ";
	cout<<"\n";
	cout.flush();
	for(int i=1;i<=n;++i)cin>>p[i],pos[p[i]]=i;
	deque<int>q(n);
	for(int i=0;i<n;++i)q[i]=i+1;
	vector<int>ans;
	while(1){
	  int x=-1;
	  for(int i=0;i<n;++i){
	  	if(q[(i+1)%n]==p[1])continue;
		if(pos[q[i]]>pos[q[(i+1)%n]]){
		  x=i;
		  break;
		}
	  }
	  if(x==-1){
		while(q[0]!=p[1]){
		  q.pb(q.front());
		  q.pop_front();
		  ans.pb(1);
		}
		break;
	  }
	  while(x--){
		q.pb(q.front());
		q.pop_front();
		ans.pb(1);
	  }
	  ans.pb(2);
	  swap(q[0],q[1]);
	}
	cout<<ans.size()<<" ";
	for(int x:ans)cout<<x<<" ";
	cout<<"\n";
	cout.flush();
	return 0;
}
```

---

### 题解 8：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：RainRecall（UID 761125）
- 发布时间：2026-05-04 16:56
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/smv2tdtc

先从置换环啥的角度考虑，发现完全不可能，于是思考是不是被诈骗了。

因为 $n\ge 3$ 所以很容易得到 $m=1$ 是不可能的，我们大胆猜测 $m=2$ 是可行的，且这两个排列比较特化。现在开始构造。

既然要求我们能构造出任意排列，那么想一下大概要有一个交换操作，不妨设为交换前两个，对应的排列就是 $2,1,3,\dots,n$。

但是这个只能交换前两个，想要交换任意两个元素怎么做？我们再构造一个排列使得它可以让整个数组循环左移一位，即构造 $2,3,\dots,n,1$，那么就可以通过以下方式构造排列：

- 从 $n$ 开始倒序确定每个位置 $i$。

- 设当前 $q_i$ 在我们正在构造的排列的当前位置是 $pos$，那么我们先左移 $pos-1$ 次，使得该元素在开头，然后不断交换、左移，直至和原本的 $[i+1,n]$ 接起来，最后再右移（可通过左移实现）回原位，即可将 $q_i$ 调整到正确位置。

分析操作次数发现小于 $2n^2$，于是可以通过。

---

### 题解 9：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：greater_than（UID 709636）
- 发布时间：2026-05-04 19:36
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/68rpe3zf

::::info[solution]
先说结论：$m=2$。

我们可以用类似冒泡排序的方法，构造一个序列为：$2,3,4,\dots,n,1$，可以发现，我们操作一次，可以让序列循环右移一位。

我们再构造排列：$2,1,3,4,\dots,n-1,n$，发现可以改变 $1$ 和 $2$ 的位置，于是做完了。
::::
::::info[Code]
```cpp
#include<bits/stdc++.h>
#define rg int
#define fo(i,l,r) for(rg i=(l);i<=(r);i++)
#define dfo(i,r,l) for(rg i=(r);i>=(l);i--)
#define fe(i,x) for(rg i=hd[x];i;i=nex[i])
#define frein freopen("in.txt","r",stdin);
#define freout freopen("out.txt","w",stdout);
#define fre(p) freopen(#p".in","r",stdin),freopen(#p".out","w",stdout);
#define outa(l,r,a) {fo(i,l,r)cout<<a[i]<<" ";cout<<"\n";}
#define BZ cout<<"----------------\n";
#define eb emplace_back
#define ll long long
using namespace std;
int n,q[1005];
vector<int>ans;
inline void solve(){
	cin>>n;
	cout<<"2\n";
	fo(i,2,n)cout<<i<<' ';
	cout<<1<<'\n';
	cout<<"2 1 ";
	fo(i,3,n)cout<<i<<' ';
	cout<<endl;
	fo(i,1,n){
		int l;
		cin>>l;
		q[l]=i;
	}
	fo(i,1,n){
		fo(j,1,n-1){
			if(q[j]>q[j+1])ans.eb(2),swap(q[j],q[j+1]);
			ans.eb(1);
		}
		ans.eb(1);
	}
	cout<<ans.size()<<' ';
	for(auto v:ans)cout<<v<<' ';
}
int main(){
	ios::sync_with_stdio(false),cin.tie(nullptr);
	int T=1;
//	cin>>T;
	while(T--)solve();
	return 0;
}
```
::::

---

### 题解 10：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：jhgfds_（UID 1024004）
- 发布时间：2026-05-04 16:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j1dcnr6a

注意到有 $2n^2$ 次操作机会，一般的排序交换次数顶多是 $n^2$。注意到冒泡排序的每一轮的交换位置是递增的，这个位置总共移动 $n^2$ 次，加起来正好。

于是我们构造两个排列：

$$p_1=(2,3,4,5,\cdots,n-1,n,1)\\p_2=(2,1,3,4,5,\cdots,n-1,n)$$

用排列一做循环移位，将交换的位置移到前两个，用排列二交换即可。

可以证明 $m=1$ 不能得到所有排列。由于要让 $1$ 可以到达所有位置，所以如果将 $i$ 向 $p_i$ 连边，则得到一个长度为 $n$ 的环，但是这样只能得到 $n$ 种排列，与总排列数为 $n!$ 矛盾（$n<n!$ 在 $n\ge3$ 时成立）。

code：

```cpp
#include<bits/stdc++.h>
#define int long long
#define low(x) ((x)&(-x))
#define y0 jp8akioi
#define y1 jbhakioi
#define yn baka24akioi
#define fls fflush(stdout)
using namespace std;
inline void read(int &x){
    x=0;char c=getchar();bool neg=0;
    for(;!isdigit(c);c=getchar())neg=(c=='-');
    for(;isdigit(c);c=getchar())x=(x<<1)+(x<<3)+(c^48);
    if(neg)x=-x;
}
inline void read(string &x){
    x="";char c=getchar();
    for(;isspace(c);c=getchar());
    for(;!isspace(c)&&c!=EOF;c=getchar())x+=c;
}
inline void read(char &x){
    x=getchar();
    while(isspace(x))x=getchar();
}
template<typename... T>
inline void read(T&... x){
    (read(x),...);
}
int n,q[505],p[505];
vector<int>ans;
void slv(){
    read(n);
    cout<<2<<endl;
    for(int i=1;i<=n;i++)cout<<i%n+1<<" ";cout<<endl;
    cout<<2<<" "<<1<<" ";for(int i=3;i<=n;i++)cout<<i<<" ";cout<<endl;
    fls;
    for(int i=1;i<=n;i++)read(q[i]),p[q[i]]=i;
    for(int i=1;i<=n;i++){
        for(int j=1;j<=n;j++){
            if(j<n&&p[j]>p[j+1])ans.push_back(2),swap(p[j],p[j+1]);
            ans.push_back(1);
        }
    }
    cout<<ans.size()<<" ";
    for(int x:ans)cout<<x<<" ";cout<<endl;
    fls;
}
signed main(){       
    slv();
    return 0;
}

```

---

### 题解 11：[AT_arc218_c] [ARC218C] Amidakuji 题解

- 作者：aeiouaoeiu（UID 475432）
- 发布时间：2026-05-04 13:28
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9x73na1o

显然 $m=1$ 不可行，因为这要求存在一个排列 $P$ 使得这个排列不断置换构成的环长恰为 $n!$，这要求至少存在长度为 $1,2,3,\ldots,n$ 的环，此时 $P$ 的长度已经超过 $n$。

下面证明 $m=2$ 可行。考虑循环位移，设第一种操作为整体循环右移一位，第二种操作为 $R[2,n]$ 循环右移一位。则可以做到交换 $R_i,R_j$，构造如下。

1. 操作一 $n-i+1$ 次，得到 $[i,i+1,\ldots,j-1,j,\ldots,n,1,2,\ldots,i-1]$；
2. 操作二 $n-j+i-1$ 次，得到 $[i,j+1,\ldots,n,1,2,\ldots,i-1,i+1,\ldots,j-1,j]$；
3. 操作一 $1$ 次，得到 $[j,i,j+1,\ldots,n,1,2,\ldots,i-1,i+1,\ldots,j-1]$。
4. 操作二 $j-i-1$ 次，得到 $[j,i+1,\ldots,j-1,i,j+1,\ldots,n,1,2,\ldots,i-1]$；
5. 操作一 $i-1$ 次，得到 $[1,2,\ldots,i-1,j,i+1\ldots,j-1,i,j+1,\ldots,n]$。

实际上逆推更容易构造。总操作次数 $2n-1$。为了方便，考虑从 $Q$ 逆推回 $[1,2,\ldots,n]$。只需要将 $Q$ 中 $i$ 放到 $Q_i$ 上即可，最多 $n$ 次操作。于是总操作次数小于 $2n^2$。

:::info[code]
```cpp
#include<bits/stdc++.h>
#define pb emplace_back
#define mp make_pair
using namespace std;
typedef long long ll;
typedef double db;
const ll maxn=300007,ee=1e18,p=998244353;
ll n,Q[maxn];
vector<ll> vec;
void SWAP(ll x,ll y){
	if(x==y) return;
	if(x>y) swap(x,y);
	for(ll i=1;i<x;i++) vec.pb(1);
	for(ll i=1;i<y-x;i++) vec.pb(2);
	vec.pb(1);
	for(ll i=1;i<n-y+x;i++) vec.pb(2);
	for(ll i=1;i<=n-x+1;i++) vec.pb(1);
}
int main(void){
    //freopen("data.in","r",stdin);
    //freopen("data.out","w",stdout);
    ios::sync_with_stdio(0);
    cin>>n;
    cout<<2<<endl;
    cout<<n<<" ";
    for(ll i=2;i<=n;i++) cout<<i-1<<" ";
    cout<<endl;
	cout<<"1 "<<n<<" ";
	for(ll i=3;i<=n;i++) cout<<i-1<<" ";
	cout<<endl;
	for(ll i=1;i<=n;i++) cin>>Q[i];
	for(ll i=1;i<=n;i++){
		for(ll j=1;j<=n;j++){
			if(Q[j]==i){
				SWAP(i,j);
				swap(Q[i],Q[j]);
			}
		}
	}
	reverse(vec.begin(),vec.end());
	cout<<vec.size()<<" ";
	for(auto x:vec) cout<<x<<" ";
    cout<<endl;
    return 0;
}
```
:::

---

### 题解 12：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：David_H_（UID 238981）
- 发布时间：2026-05-04 13:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/n4ul5wc1

## 题意

找到置换群 $S_n$ 的元素个数最少的生成元，并给出 $\pi\in S_n$ 在这个生成元下的生成方式。

## 思路

抽象代数结论题？！

显然 $n\geq 3$ 有 $\min m=2$，这是因为我们可以取 $(1,2)$ 与 $(1,2,\cdots, n)$ 这两个作为生成元。

::::info[$m>1$ 的证明]
以下默认 $n\geq 3$。

这是因为如果 $m=1$，这说明 $S_n=\left<\pi\right>, \exists\pi\in S_n$，进而 $\operatorname{ord}\pi=|S_n|=n!$。而熟知 
$$\operatorname{ord}\pi\leq\max_{\sum k_i=n,k_i\geq 1}\left\{\operatorname{lcm}\limits_{i=1}^n (k_i)\right\}\leq\max_{\sum k_i=n,k_i\geq 1}\prod_{i=1}^m k_i<(n/m)^m<e^{n/e}<n!$$

这推出了矛盾！

事实上一个更紧的估计由 Landau 给出。若规定
$$
g(n):=\max_{\sum k_i=n,k_i\geq 1}\left\{\operatorname{lcm}\limits_{i=1}^n (k_i)\right\},
$$
Landau 提出
$$
\log g(n)\sim \sqrt{n\log n}.
$$
而 Stirling 给出 $\log n!\sim n\log n$，这也可以同样证明。
::::

然后做完了。构造一个 $O(n^2)$ 的交换是容易的，我们可以仿照冒泡排序的思路。

## Code

```cpp
#include <bits/stdc++.h>

using std::endl;
using std::max, std::min;
using std::vector, std::pair, std::string, std::cin, std::cout;

#define all(x) std::begin(x), std::end(x)
#define sz(x) (int) (x).size()

using i64 = long long;
using u64 = unsigned long long;
using i128 = __int128_t;
using u128 = __uint128_t;
using pii = pair<int, int>;
using vi = vector<int>;

int main() {
    cin.tie(nullptr)->sync_with_stdio(false);
    int n;
    cin >> n;
    if (n == 1) {
        cout << 1 << endl << 1 << endl;
        int q;
        cin >> q;
        cout << 0 << endl;
        return 0;
    } else if (n == 2) {
        cout << 1 << endl << 2 << ' ' << 1 << endl;
        int q1, q2;
        cin >> q1 >> q2;
        if (q1 == 1)
            cout << 0 << endl;
        else
            cout << 1 << ' ' << 1 << endl;
        return 0;
    }
    cout << 2 << endl;
    vi p1(n), p2(n);
    iota(all(p1), 1);
    std::swap(p1[0], p1[1]);
    for (int i = 0; i < n; i++)
        cout << p1[i] << " ";
    cout << endl;
    for (int i = 0; i < n; i++)
        cout << (p2[i] = (i + 1) % n + 1) << " ";
    cout << endl;
    vi q(n), inv(n + 1, 0);
    for (int i = 0; i < n; i++) {
        cin >> q[i];
        inv[q[i]] = i;
    }
    vi r(n);
    iota(all(r), 1);
    vi ans;
    auto modify = [&](int id, const vi &p) {
        ans.push_back(id);
        vi tmp(n);
        for (int i = 0; i < n; i++) {
            tmp[i] = r[p[i] - 1];
        }
        r.swap(tmp);
    };
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - 1; j++) {
            if (inv[r[0]] > inv[r[1]])
                modify(1, p1);
            modify(2, p2);
        }
        modify(2, p2);
    }
    while (r[0] != q[0])
        modify(2, p2);
    cout << ans.size() << ' ';
    for (int x : ans)
        cout << x << ' ';
    cout << endl;
    return 0;
}
```

---

### 题解 13：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：eXquisite_crYstalZ（UID 551673）
- 发布时间：2026-05-04 11:25
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ezlfuvtg

这是普及组题目，还是群论？

发现 $k$ 的限制很奇怪：$0 \le k \le 2N^2$，这启示我们或许可以用 $O(N^2)$ 的比较排序算法。然后或许就能想到也许冒泡排序是可行的。

这样就有一个 $m=N-1$ 的做法：

$$P_i=(1,2,\cdots,i-1,i+1,i,i+2,\cdots,N)$$

不过这个做法的 $m$ 还是太大了。我们发现这种做法构造出来的 $P_i$ 之间都很像，只需要整体循环移位若干次就能让任意两个 $P_i$ 变成相等的，而正好 $k$ 有一个两倍常数，允许我们进行 $N^2$ 次移位，因此这题的 $m_{\min}=2$，构造：

$$P_1=(2,1,3,4,\cdots,N)$$
$$P_2=(2,3,4,\cdots,N,1)$$

剩下的部分就是进行冒泡排序。

```cpp
#include <cstdio>
#include <iostream>
#include <cstring>
#include <algorithm>
#include <vector>

using namespace std;

const int N = 510;

int n;
int a[N];
int q[N], revq[N];
vector<int> op;

bool cmp(int x, int y){
    return revq[x] < revq[y];
}

int main(){
    scanf("%d", &n);
    printf("2\n");
    printf("2 1 ");
    for(int i = 3; i <= n; i++)
        printf("%d%c", i, " \n"[i == n]);
    for(int i = 1; i < n; i++)
        printf("%d ", i + 1);
    puts("1");
    fflush(stdout);
    for(int i = 1; i <= n; i++){
        scanf("%d", &q[i]);
        revq[q[i]] = i;
        a[i] = i;
    }
    for(int i = 1; i <= n; i++){
        for(int j = 1; j < n; j++){
            if(!cmp(a[j], a[j + 1])){
                op.push_back(1);
                swap(a[j], a[j + 1]);
            }
            op.push_back(2);
        }
        op.push_back(2);
    }
    printf("%d", op.size());
    for(int x : op)
        printf(" %d", x);
    puts("");
    fflush(stdout);
    return 0;
}
```
用群论的视角理解，本质上是在问用最少几个生成元，能生成整个对称群 $S_N$，这题有 $N\ge3$，因此 $S_N$ 不是循环群，$m$ 取不到 $1$。而最经典的生成元对就是一个交换 $(1 \, 2)$ 一个循环 $(1\,2\,\cdots\,N)$，对应的就是这种构造方法。

---

### 题解 14：题解：AT_arc218_c [ARC218C] Amidakuji

- 作者：WaterM（UID 943083）
- 发布时间：2026-05-04 10:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qkgqa2le

考虑冒泡排序。

$m=1$ 肯定爆了。

$m=2$ 的时候，考虑一个排列是 $2,3,4, \dots, n, 1$，相当整体循环移位。

第二个排列是 $2, 1, 3, 4, \dots$。相当于交换 $1, 2$。

那冒泡排序每一轮可以先循环移位，再在 $1, 2$ 交换。每轮最多 $2n$ 次置换，总次数不超过 $2n^2$。

---

