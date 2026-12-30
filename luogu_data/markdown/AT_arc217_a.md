# AT_arc217_a [ARC217A] Min of Sum of XOR

- 难度：提高+/省选−（difficulty=4）
- 标签：字典树 Trie, 构造, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc217_a

## 题目描述

给定一个正整数 $N$。

请找到一个排列 $P=(P_1,P_2,\ldots,P_N)$，它是 $(1,2,\ldots,N)$ 的一个排列，使得 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$ 的值最小。

其中，$\displaystyle \bigoplus_{1\le j\le i} P_j$ 表示 $P_1,P_2,\ldots,P_i$ 的按位异或（bitwise XOR）。

你需要解决 $T$ 个测试用例。

什么是按位异或（bitwise XOR）？  
对于非负整数 $A$ 和 $B$，$A \oplus B$ 的定义如下：

- 在 $A \oplus B$ 的二进制表示中，如果在 $A$ 和 $B$ 的二进制的第 $2^k$ 位（$k\geq 0$）恰好有一个为 $1$，则该位为 $1$，否则为 $0$。

例如，$3 \oplus 5 = 6$（二进制：$011 \oplus 101 = 110$）。

一般而言，对于 $k$ 个非负整数 $p_1, p_2, ..., p_k$，它们的按位异或为 $(\dots ((p_1 \oplus p_2) \oplus p_3) \oplus \dots \oplus p_k)$，并且可以证明，不管异或的顺序如何，结果都一样。

## 输入格式

输入以标准输入给出，格式如下：

> $T$  
> $\text{case}_1$  
> $\text{case}_2$  
> $\vdots$  
> $\text{case}_T$

每个测试用例格式为：

> $N$

## 输出格式

按测试用例顺序输出答案，每个答案占一行。

对于每个测试用例，输出一个排列 $P=(P_1,P_2,\ldots,P_N)$，使得 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$ 的值最小。排列中的数用空格隔开。

如果有多个满足条件的排列，输出任意一个均可。

## 样例

### 样例输入 #1

```text
3
3
1
7
```

### 样例输出 #1

```text
1 3 2
1
4 5 3 2 6 7 1
```

## 提示

### 样例解释 1

以第一个测试用例为例：

如果 $P=(1,3,2)$，则 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j=1 + (1 \oplus 3) + (1 \oplus 3 \oplus 2) = 1+2+0=3$。

$\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$ 的值不能小于 $3$，所以输出 $P=(1,3,2)$ 是正确的。

输出 $P=(2,3,1)$ 也是正确的。

### 数据范围

- $1\le T\le 10^3$
- $1\le N$
- 所有测试用例中 $N$ 的总和至多为 $2\times 10^5$
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 15 篇，已抓取 15 篇）

### 题解 1：xor：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：fish_love_cat（UID 754021）
- 发布时间：2026-04-07 11:30
- 点赞：12
- 原文链接：https://www.luogu.com.cn/article/67skd9nz

[经典结论](https://www.luogu.com.cn/article/2r14fmeu)：

对于函数

$$f(n)=\operatorname\oplus_{i=1}^ni$$

我们有

$$f(n) = \left\{\begin{aligned} n \space (n \equiv 0 \pmod 4) \\ 1 \space (n \equiv 1 \pmod 4) \\n+1 \space (n \equiv 2 \pmod 4) \\0 \space (n \equiv 3\pmod 4) \end{aligned}\right.$$

---

注意到 $n\equiv1\pmod4$ 和 $n\equiv3\pmod4$ 的结果非常优秀，而且似乎是规避不掉的。

那么考虑尽可能的保留成这样的形式，在此基础上尽可能让 $n\equiv0\pmod4$ 和 $n\equiv2\pmod4$ 结果的和变小。

为了保留 $n\equiv1\pmod4$ 和 $n\equiv3\pmod4$ 时的情况，我们此时能进行的操作其实只有对一个严格升序排列交换 $(2k,2k+1)$ 的数字。

交换后该位的贡献变为 $f(n)\oplus n \oplus(n+1)$。

分类讨论。

+ 当 $n\equiv 0$ 时，若交换贡献变为 $n+1$，变劣。
+ 当 $n\equiv 2$ 时，若交换贡献变为 $n$，变优。

于是就做完了。

```cpp
inline void solve(){
    int n=read();
    if(n<=2){
        for(int i=1;i<=n;i++)
        cout<<i<<' ';
        cout<<'\n';
    }else{
        cout<<"1 3 2 ";
        for(int i=4;i+1<=n;i+=2)
        if(i%4==0)cout<<i<<' '<<i+1<<' ';
        else cout<<i+1<<' '<<i<<' ';
        if(n%2==0)cout<<n;
        cout<<'\n';
    }
}
//「只要能维持现在的成绩，应该就能以资优生身分升学吧。
// 不过，要更留意平时的操行喔。」

//「我会努力烟灭证据的。」
```

---

### 题解 2：ARC217A

- 作者：XXh0919（UID 814145）
- 发布时间：2026-04-05 21:38
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/vndyxoq6

终于是一眼就知道做法了啊。

## 题意

给一个正整数 $n$，你需要构造一个 $1$ 到 $n$ 的排列使 $\sum_{i=1}^n\bigoplus_{j=1}^i P_j$ 最小。$T$ 组数据。

$1\le T\le10^3$，$1\le n\le 2\times10^5$。

## 解法

第一眼直接就想到了 $O(Tn!\cdot n^2)$ 的暴力做法啊，但是是个人都知道过不了。

考虑另一种做法。分析题目，要让异或和的和最小，实际上只需要异或和最小，这种问题很容易想到使用 0/1 trie 维护。

那么到底是不是用 0/1 trie 呢？继续分析题目，我们发现，对于这 $n!$ 个排列，她们所产生的 $n!$ 个 trie 是完全一样的。那么我们用 trie 维护这些数与排列长什么样是无关的，所以可以用 0/1 trie。

那么接下来就简单了。我们先把 $1$ 到 $n$ 扔到 0/1 trie 上面，然后维护一个前缀异或和 $sum$，每次在 trie 上找到与 $sum$ 异或起来最小的数 $x$，然后把 $x$ 加入答案并从 trie 上删掉。然后就做完了。

还是蛮简单的。

[Submission](https://atcoder.jp/contests/arc217/submissions/74713390)，28ms，挺快的。

---

### 题解 3：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：jianghz（UID 928326）
- 发布时间：2026-04-16 20:29
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/miiyw4it

构造题。

::::info[hint1]
$\bigoplus\limits_{i=1}^n i$ 的值，有没有什么规律？
::::
::::info[hint2]
考虑 $n\bmod4$ 与异或和的关系。
::::
::::success[solution]
发现异或的规律是四个一组，第一个是 $4$ 的倍数，此时，这一组的异或和为 $0$，比如 $4\oplus5\oplus6\oplus7=0$。

所以我们就要把这样的数放在一起。

但是组内的排序需要斟酌一下，贪心地想，把小的排在前边是优的，所以第一个放 $0$，第二个放 $1$，这两个是可以证明最优的，接着，考虑 $2$ 和 $3$ 的放法。发现当前异或和为奇数，所以放 $3$ 会减 $1$，这是更优的，于是最后的放置方法就是 $0,1,3,2$（对 $4$ 取模）。

然后放到最后一组实在没有 $3$ 了直接放 $2$ 就好了。
::::
::::success[代码]
```cpp
#include <bits/stdc++.h>
using ll = long long;
constexpr int N = 2e5 + 5;
namespace JIANGHZ
{
    void solve()
    {
        int n; std::cin >> n;
        std::vector < int > ans;
        for (int i = 0; i + 3 <= n; i += 4){
            ans.push_back(i);
            ans.push_back(i + 1);
            ans.push_back(i + 3);
            ans.push_back(i + 2);
        }
        if (n % 4 == 0){
            ans.push_back(n);
        }
        if (n % 4 == 1){
            ans.push_back(n - 1);
            ans.push_back(n);
        }
        if (n % 4 == 2){
            ans.push_back(n - 2);
            ans.push_back(n - 1);
            ans.push_back(n);
        }
        if (n % 4 == 3){
            ans.push_back(n - 3);
            ans.push_back(n - 2);
            ans.push_back(n);
            ans.push_back(n - 1);
        }
        for (int i = 1; i <= n; i++) std::cout << ans[i] << " ";
        std::cout << std::endl;
    }
    void MAIN()
    {
        int t = 1; std::cin >> t; while (t--) solve();
    }
};
int main() { return JIANGHZ::MAIN(), 0; }
```
::::

---

### 题解 4：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：clarinet_pht（UID 1128474）
- 发布时间：2026-05-12 16:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/d9tx5lpi

## 题解：AT_arc217_a [ARC217A] Min of Sum of XOR
### 题目描述
给定一个正整数 $N$。

请找到一个排列 $P=(P_1,P_2,\ldots,P_N)$，它是 $(1,2,\ldots,N)$ 的一个排列，使得 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$ 的值最小。

### 思路
考虑一个数 $x$ 异或另一个数 $y$，什么情况值最小？显然是 $x$ 的二进制的每一位都和 $y$ 的每一位尽量相同，这时异或起来是最小的。因为我们要查询每个数的每一位，根据以往的经验，很~~不~~自然地想到 0/1 trie。

所以我们把 $1$ 到 $n$ 里的所有数全部放到树里面。记录一下目前的前缀异或和，对于当前这一位，在树中查询剩余数中和其异或值最小的数，输出查询到的数，然后把它从树中删去就行。

具体来说，若 $x$ 二进制的第 $i$ 为是 $ch_i$，则最优策略就是第 $i$ 位选和 $ch_i$ 相同的数，因为这样可以使值减小 $2^i$，这样比后面全部选相同的，减少 $2^0+2^1+2^2+\cdots+2^{i-1}$ 还要多。否则只能取和 $ch_i$ 不同的了。

答案在遍历过程中就求出来了。

### 代码
```cpp
#include<bits/stdc++.h>
using namespace std;

int n,tot;
int tr[6000010][2],h[6000010],a[200010];
void add(int x)
{
	int u=0;
	for(int i=30;i>=0;i--)
	{
		int ch=(x>>i)&1;
		if(!tr[u][ch])
			tr[u][ch]=++tot;
		u=tr[u][ch];
		h[u]++;
	}
}
int get(int x)
{
	int u=0,sum=0;
	for(int i=30;i>=0;i--)
	{
		int ch=(x>>i)&1;
		if(tr[u][ch]&&h[tr[u][ch]]>0)
		{
			u=tr[u][ch];
			sum|=ch<<i;
		}
		else
		{
			u=tr[u][ch^1];
			sum|=(ch^1)<<i;
		}
		h[u]--;
	}
	return sum;
}
void solve()
{
	for(int i=0;i<=tot;i++)
	{
		tr[i][0]=tr[i][1]=0;
		h[i]=0;
	}
	tot=0;
	cin>>n;
	for(int i=1;i<=n;i++)
		add(i);
	int now=0;
	for(int i=1;i<=n;i++)
	{
		int qwq=get(now);
		now=now^qwq;
		cout<<qwq<<" ";
	}
	cout<<"\n";
}
int main()
{
	int t;
	cin>>t;
	while(t--)
		solve();
	return 0;
}
```
### 后话
同机房的大佬说不用 0/1 trie 也可以做，但我没听懂，遂不讲。

---

### 题解 5：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：WoW_BBQ（UID 938556）
- 发布时间：2026-04-18 13:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v5z5n6qz

奇妙构造题。

我们观察样例，发现 $i$ 与 $i+1$ 很多时候在一起。

又考虑到 $\bigoplus_{i=1}^{n}i$ 的性质，我们给出构造：

:::info[构造]
考虑到 $\bigoplus_{i=1}^{n}i$ 的值以四个数为一周期，我们就四个四个连续的数分一组，先撇开 $1$ 放在最前面。

则我们在第 $k$ 组放入 $4k-1$，$4k-2$，$4k$，$4k+1$。

这样子的异或值分别为 $4k-2$，$0$，$4k$，$1$，相当于一个数完美抵消了另一个数，不可能抵消更多了。

我们在此基础上对 $n$ 为偶数时，修正大小超过 $n$ 的数的至 $n$ 即可。
:::

:::info[代码]
```cpp
#include<bits/stdc++.h>
#define ll long long
#define db double
#define pii pair<ll,ll>
using namespace std;
const ll mx=2e5+5;
ll n,ans[mx];
inline void init(){
    ans[1]=1;
    for(int i=2;i<=mx-5;i++){
        if(i%4==2||i%4==3)ans[i]=i^1;
        else ans[i]=i;
    }return ;
}
int main(){
    ios::sync_with_stdio(0);
    cin.tie(0);cout.tie(0);
    int T;cin>>T;
    init();
    while(T--){
        cin>>n;
        for(int i=1;i<=n;i++)cout<<(ans[i]>n?n:ans[i])<<" ";
        cout<<"\n";
    }
    return 0;
}
```

:::

---

### 题解 6：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：ACQian（UID 754437）
- 发布时间：2026-04-11 16:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q5boxsfz

# [ARC217A Min of Sum of XOR](https://atcoder.jp/contests/arc217/tasks/arc217_a) 题解
## 解题思路
解题思路这道题的核心目标是构造一个排列，使得前缀异或和的累加总和 $\sum_{i=1}^N \bigoplus_{j=1}^i P_j$ 最小。

首先，考虑异或运算的基本性质：对于任意非负整数 $x$，相邻的偶数和奇数满足：
$$2x \oplus (2x+1) = 1$$
这意味着，若我们将相邻的偶数和奇数成对处理，每对的异或和均为 $1$。连续出现两对时，它们的异或和将互相抵消，即 $1 \oplus 1 = 0$。我们需要利用这个规律让前缀异或和频繁归零。

由于数字 $1$ 无法找到一个正整数与其凑成上述形式（因为 $0 \notin P$），我们先将 $1$ 视为特殊数字，留到最后处理。假设 $k$ 为小于等于 $N$ 的最大奇数。我们可以将区间 $[2, k]$ 中的数字以 $4$ 个为一组进行构造。

对于第 $i$ 组（$1 \le i \le \lfloor k/4 \rfloor$），相关的四个数字为 $4i-2, 4i-1, 4i, 4i+1$。若按顺序排列，前缀异或和的变化过程为（假设进入该组前异或和为 $0$）：
- 异或 $4i-2 \rightarrow 4i-2$
- 异或 $4i-1 \rightarrow 1$
- 异或 $4i \rightarrow 4i+1$
- 异或 $4i+1 \rightarrow 0$

为了使得中间过程的异或和更小，可以交换后两项的位置，采用 $4i-2, 4i-1, 4i+1, 4i$ 的排列顺序。此时前缀异或和序列变为：$4i-2, 1, 4i, 0$。由于 $4i < 4i+1$，这样构造产生的中间累加值更小。

处理完所有 $4$ 个一组的数字后，根据 $k \bmod 4$ 的结果处理剩余数字：
- 若 $k \bmod 4 = 3$，说明剩下两个数字 $k-1$ 和 $k$。它们正好构成一对 $2x, 2x+1$，将其放置在序列中后，当前前缀异或和会从 $0$ 变为 $1$。接着放入之前落单的数字 $1$。
- 当 $k \bmod 4 = 1$ 时，跳过凑对步骤，直接输出落单的 $1$（若原数 $N$ 为偶数，即 $k < n$，则在最后补上 $N$）。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,t;

int main(){
	cin >> t;
	while(t --){
		cin >> n;
		int k = n;
		if(n % 2 == 0)	k --;
		for(int i = 1;i <= k / 4;i ++){
			cout << 4 * i - 2 << " " << 4 * i - 1 << " " << 4 * i + 1 << " " << 4 * i <<" ";
		}
		if(k % 4 == 3)	cout << k - 1 << " " << k << " ";
		cout << 1 << " ";
		if(k < n)	cout << n;
		cout << endl;
	}
	return 0;
}
```

---

### 题解 7：【ARC#217】A题题解

- 作者：flywen（UID 939027）
- 发布时间：2026-04-05 21:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/7ipi4x6f

唯一会的一道题（哭）。赛时先写个暴力打印所有最优解，由于太菜瞪了半天没看出有啥规律，用 Trie 树做了（还是说正解就是 Trie 树）。

#### 题面
求一个 $N$ 的排列 $p$ 使得前缀异或和之和最小，即最小化 $\sum_{i=1}^N {\oplus_{j=1}^i{p_i}}$。

$T$ 组数据。

$T\leq10^3,\sum N \leq 2 \times 10^5$。

#### 题解

定义前缀异或和 $s_i=\oplus_{i-1}^i{p_i}$。

通过观察样例或者暴力可以发现对于 $i\leq2$，$p_i$ 的二进制都与 $s_{i-1}$ 很相似。

大胆猜测就是贪心，即当填完 $i-1$ 时，对于剩下没有使用的数中取与 $s_{i-1}$ 异或最小的数作为 $p_i$。

查询与已知值异或最小，用 Trie 树即可。

具体过程，对于 $p_1$ 可以取 $1$，然后往 Trie 树中插入 $2$ 到 $N$，为沿途每个 Trie 树节点的计数 $+1$。查询时判断是否能往二进制相同的方向走，将该节点计数 $-1$ 表示删掉这个数，同时计算选择的数作为 $p_i$。

具体实现详见代码，时间复杂度 $O(N\log N)$。

::::success[代码]
```cpp

int n,sum; //sum表示s_i，即前缀异或和
int a[N]; //最终答案，可以不用存

//由于Trie树结构一致，所以不用每次重新建一遍
int tot; //tot表示Trie树新开节点
int ch[N][2]; //左右儿子
int cnt[N]; //计数

void add(int v){ //插入v
	int x = 0;
	for(int i = 20;i >= 0;--i){
		int p = (v>>i)&1;
		if(!ch[x][p])ch[x][p] = ++tot;
		x = ch[x][p];
		cnt[x]++;
	}
}

int query(int v){ //询问与v异或值最小的数
	int res = 0,x = 0;
	for(int i = 20;i >= 0;--i){
		int p = (v>>i)&1;
		if(ch[x][p] && cnt[ch[x][p]]){
			res |= ((p) * (1<<i));
			x = ch[x][p];
		}
		else{
			res |= ((!p) * (1<<i));
			x = ch[x][!p];
		}
		cnt[x]--;
	}
	return res;
}

int main(){
	int T = in();
	while(T--){
		n = in();
		for(int i = 2;i <= n;++i)add(i); //全部插入
		a[1] = sum = 1;
		for(int i = 2;i <= n;++i){
			a[i] = query(sum);
			sum ^= a[i];
		}
		for(int i = 1;i <= n;++i)printf("%d ",a[i]);
		printf("\n");
	}
	I love mika
}
```
::::

---

### 题解 8：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：Expert_Dream（UID 768530）
- 发布时间：2026-04-08 00:10
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v45xniue

贪心做法，直接使用字典树维护。

对于目前累计异或和为 $c$，那肯定要找一个 $c \oplus x$ 最小的 $x$。

于是可以开字典树维护剩余所有数的二进制。

可以在 $\log n$ 的时间内查到与他异或最小的。然后更新 $c$ 即可。

---

### 题解 9：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：greater_than（UID 709636）
- 发布时间：2026-04-07 09:01
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1lybv76l

呜呜呜，赛时只过了 $A$，幸好没报等级分，虽然报了能加一两分。

## 题意：
给你一个 $n$，构造一个 $1 \sim n$ 的排列 $p$，使得 $\sum\limits_{i=1}^{n}\oplus_{j=1}^{i}$ 的值最大。

## 思路：
容易发现一个关于 $\oplus$ 的性质：令 $i=4k(0\le k)$，有 $i \oplus (i+1) \oplus (i+2) \oplus (i+3) =0$，原因显然：这四个数二进制下除前两位都相同，且后两位异或和为 $0$。

于是我们将其四个分一组 $1,2,3$ 除外，容易发现异或和为 $0$，一组的异或值只会影响到组内的答案，发现最优是 $1,2,4,3$，但是我们发现最后剩出的一组有长度可能是 $1 \sim 3$，这个是好做的，$1$ 的情况构造 $1$，$2$ 的情况构造 $1,2$，$3$ 的情况构造 $1,3,2$，然后就做完了。

[Ac submission](https://atcoder.jp/contests/arc217/submissions/74712906)
### AC code:
```cpp
#include<bits/stdc++.h>
using namespace std;
void dfs(int n,int o,vector<int>&v){
 	if(n==0){if(o!=0)v.push_back(o);return;}	
 	if(n==1){if(o!=0)v.push_back(o);v.push_back(o+1);return;}
 	if(n==2){if(o!=0)v.push_back(o);v.push_back(o+1);v.push_back(o+2);return;}
 	if(n==3){if(o!=0)v.push_back(o);v.push_back(o+1);v.push_back(o+3);v.push_back(o+2);return;}
 	int k=1;
 	while((k<<1)<=n)k<<=1;
 	dfs(k-1,o,v);
 	dfs(n-k,o+k,v);
}
int main(){
	ios::sync_with_stdio(false);
	cin.tie(nullptr);
	int T,n;
	cin>>T;
	while(T--){
  		cin>>n;
  		vector<int>v;
  		dfs(n,0,v);
  		for(auto V:v)cout<<V<<" ";
  		cout<<'\n';
 	}
}
```

---

### 题解 10：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：OrangeJuice9（UID 936554）
- 发布时间：2026-05-12 11:49
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/04wln3p4

### 题意
给你一个 $n$，叫你构出一个排列 $P$，使得这个序列的前缀异或和最小。

### 思路
做这道题之前，我们首先得知道一个性质：如果 $x$ 为偶数，则 $x$ 异或 $x+1$ 的值为 $1$。  
于是我们可以将序列里的每个偶数与比它大 $1$ 的奇数一起放。  
此时我们考虑一下它们两个释放的顺序。  
因为我们是两两配对的一起放的，所以前面的异或值一定为 $0$ 或 $1$。  
所以在前面的异或值为 $1$ 的情况下，我们先放奇数。异或值为 $0$ 时先放偶数。这样可以让值最小。  
当 $n$ 为偶数时，$n$ 就没有配对的奇数了。  
所以我们把 $n$ 放在最后面，让它不影响前面的答案即可。  
$1$ 的位置无所谓，可以放到最前或最后。

### code
```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
int t,n,tot,a[12];
bool flg;
void solve()
{
	cin>>n;
	flg=n%2;tot=1;
	if(n%2==1)
	{
		for(int i=1;i<n;i++)
		{
			cout<<tot+1+(flg^(i%2))<<" ";
			if(i%2==0) flg^=1,tot+=2;
		}
		cout<<1<<"\n";
	}
	else
	{
		cout<<1<<" ";
		for(int i=1;i<n-1;i++)
		{
			cout<<tot+1+(flg^(i%2))<<" ";
			if(i%2==0) flg^=1,tot+=2;
		}
		cout<<n<<"\n";
	}
}
signed main()
{
	cin>>t;
	while(t--) solve();
	return 0;
}
```

---

### 题解 11：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-04-11 07:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/46k4fo6q

赛时神秘思路。  
考虑在拆位后每一位对答案的贡献。那么对于这一位，只有在第奇数个出现的和下一个出现的之间的会产生贡献，那么我们就考虑每一次选的数都能覆盖前缀的异或和，最小化对答案的贡献。  
打表发现，前三个可以按照 $1 \ 3 \ 2$ 的顺序把前缀和干到 $0$。对于后面的每四个分一组，按照 $x \ x + 1 \ x + 3 \ x + 2$ 的顺序排就行了。  
对于末尾的几个，分讨即可。

---

### 题解 12：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：Awakend_Wolf_Kng（UID 1817781）
- 发布时间：2026-04-07 14:21
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/2ojodkbk

## 题目翻译
构造一个排列 $P=a_1,a_2,...,a_n$，使得 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$ 最小。

## 分析
首先，我们来看一下这个问题：
> 已知正整数 $p$ 与一个集合 $Q=a_1,a_2,...,a_m$，找到 $q \in Q$ 使  $p \oplus q$ 最小。

这里给出解释：

1. 当 $p = q$ 时，$p \oplus q$ 最小，为 $0$。
2. 此时，如果 $p$ 与 $q$ 在二进制中前缀相同的位越多，则 $p \oplus q$ 越小。
3. 如果，$q1,q2$ 均 $\in Q$，且 $q1,q2$ 与 $p$ 在二进制中前缀相同的位一样，则跳过这个不同的位，继续比较后面的二进制位。

那么，如何实现呢？

我们有一种叫做**字典树**的数据结构，可以做到这一点，这里我们不赘述关于字典树的东西。

那么，我们从最高位开始，尽量匹配与目标数相同的二进制位，就可以做到最小的 $\displaystyle \sum_{i=1}^N \bigoplus_{1\le j\le i} P_j$。

## Code
```cpp
#include<bits/stdc++.h>
using namespace std;
struct node{
    int ch[2];
    int cnt;
};
vector<node> t;
void push(int x){
    int v=0; t[v].cnt++;
    for(int i=25;i>=0;i--){
        int nt=(x>>i)&1;
        if(t[v].ch[nt]==-1){ t[v].ch[nt]=t.size(); t.push_back({{-1,-1},0}); }
        v=t[v].ch[nt]; 
        t[v].cnt++;
    }
}
int out(int x){
    int v=0; 
    int res=0;
    for(int i=25;i>=0;i--){
        int gl=(x>>i)&1;
        if(t[v].ch[gl]!=-1&&t[t[v].ch[gl]].cnt>0){
            v=t[v].ch[gl];
            res|=(gl<<i);
        }else{
            int f=gl^1;
            v=t[v].ch[f];
            res|=(f<<i);
        }
    }
    cout<<res<<" ";
    v=0; 
    t[v].cnt--;
    for(int i=25;i>=0;i--){
        int nt=(res>>i)&1;
        v=t[v].ch[nt]; 
        t[v].cnt--;
    }
    return res;
}
int main(){
    int T;
    cin>>T;
    while(T--){
      t.push_back({{-1,-1},0});
        int n;
        cin>>n;
        for(int i=1;i<=n;i++) push(i);
        int cur=0;
        for(int i=1;i<=n;i++){
            cur^=out(cur);
            
            
        }
        cout<<endl;
    }
}
```

---

### 题解 13：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：zhujianheng（UID 941743）
- 发布时间：2026-04-08 22:45
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t08ibhvj

赛时神秘做法。

首先用暴力构造出一个 $n=11$ 的字典序最小排列。然后我们可以发现，我们构造出来每次的前缀异或和都包含于现在构造的这个数，例如，对于 $n=4$ 而言，我通过暴力构造出来的排列 $1,3,2,4$，前缀异或和为 $1,2,0,4$。显然 $1$ 的二进制包含于 $3$，$2$ 的包含于 $2$，$0$ 的包含于 $4$。用一个 set 存一下然后暴力去遍历，找到合适解就退出即可。

其实我观察到，这个排列其实就是 $1,3,2,4,5,7,6,8,\cdots$ 下去的这种形式，我们这里的遍历复杂度是 $O(d(n))$，$d(n)$ 是长度为 $n$ 的构造出来的逆序对的数量。故遍历复杂度 $O(n)$。加上 set 的复杂度，总时间复杂度 $O(n \log n)$。

---

### 题解 14：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：Exscallop64_（UID 732034）
- 发布时间：2026-04-06 10:06
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/1pdjxpwa

## 题目简述

给定 $n$，求一个 $1 \sim n$ 的排列 $p_1,p_2,\dots,p_n$，使得 $\sum\limits_{i=1}^{n} \oplus_{j=1}^{i} p_j$ 最小。

## 思路

我们考虑从前往后确定，第一位肯定填 $1$，对于当前位置 $i$（$2 \le i \le n$），设 $\oplus_{j=1}^{i-1} p_j$ 为 $k$，感知一下，我们肯定是想在 $i$ 填一个剩余的数 $x$，使得 $x \oplus k$ 尽可能小。相当于你肯定是想通过异或把 $k$ 的最高位 $1$ 抹掉，能抹则抹，然后再想把次高位的 $1$ 抹掉，以此类推。

然后手玩得出一个序列：`1 3 2 4 5 7 6 8 9 10...`，你发现 $n=7$ 时按此构造确实是最优的，而且有规律。

为什么这是对的？考虑邻项交换法，按上述方法得到 $p$，对于 $i$（$1 \le i < n$），我们假设交换 $p_i,p_{i+1}$，得到新排列 $p'$，不难发现，对于其他所有不为 $i$ 的位置 $j$，均有 $\oplus_{x=1}^{j} p_x = \oplus_{x=1}^{j} p'_x$。再令 $k = \oplus_{j=1}^{i-1} p_j$，因为按此构造 $p_i$ 我们选的是剩余数中异或 $k$ 最小的，所以 $p_i \oplus k < p_{i+1} \oplus k = p'_i \oplus k$，即 $\oplus_{x=1}^{i} p_x < \oplus_{x=1}^{i} p'_x$。那么，$p'$ 比 $p$ 更劣，故 $p$ 是最优的。

所以该贪心是正确的，而且序列有规律，但是我眼瞎维护了一个 01-trie。可以维护子树中数的个数 $c_u$，删除数 $x$ 时把根节点到它的路径上所有的点的 $c_u$ 减一即可。

时间、空间复杂度 $O(\sum n \log n)$。

```cpp
#include<bits/stdc++.h>

using namespace std;

const int MAXN = 2e5 + 5;

int n, nxt[MAXN * 18][2], tot, sz[MAXN * 18];//实现中用 sz[u] 代替了 c[u]

void Insert(int x){
  for(int i = 17, p = 0; i >= 0; i--){
    int c = x >> i & 1;
    if(!nxt[p][c]) nxt[p][c] = ++tot;
    sz[p = nxt[p][c]]++;
  }
}

void Clear(int u){
  for(int c : {0, 1}){
    if(nxt[u][c]) Clear(nxt[u][c]), nxt[u][c] = 0;
  }
}

void Solve(){
  cin >> n;
  tot = 0;
  for(int i = 2; i <= n; i++) Insert(i);
  for(int i = 1, num = 1, res = 1; i <= n; i++){
    cout << num << ' ';
    num = 0;
    //res 即为 k，前缀异或和
    for(int j = 17, p = 0; j >= 0; j--){
      num <<= 1;
      int c = res >> j & 1;
      if(sz[nxt[p][c]]) num += c, p = nxt[p][c];
      else num += c ^ 1, p = nxt[p][c ^ 1];
    }//求出 num ^ res 最小的 num
    res ^= num;//更新前缀异或和
    for(int j = 17, p = 0; j >= 0; j--){
      p = nxt[p][num >> j & 1];
      if(!p) break;
      sz[p]--;
    }//删除
  }
  cout << '\n';
  Clear(0);
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  int T; for(cin >> T; T; Solve(), T--);
  return 0;
}
``````

---

### 题解 15：题解：AT_arc217_a [ARC217A] Min of Sum of XOR

- 作者：Tiger_Rory（UID 680295）
- 发布时间：2026-04-07 19:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/jqfq86s9

考虑到异或运算的性质，容易发现让数值相邻的两个数去运算是最优的。接着，我们考虑把 $n$ 个数分成若干对，做每一对时看做到上一位时二进制最低位是 $1$ 还是 $0$，如果是 $1$ 就先放最低位是 $1$ 的，否则反过来。这样就做完了。

---

