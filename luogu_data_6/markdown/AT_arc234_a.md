# AT_arc234_a [ARC234A] Reverse, Recurse

- 难度：省选/NOI−（difficulty=6）
- 标签：树状数组, 剪枝, Ad-hoc
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc234_a

## 题目描述

给定 $(1,2,\cdots,N)$ 的一个排列 $P=(P_1,P_2,\ldots,P_N)$。对于满足 $1\leq L\leq R\leq N$ 的整数 $L,R$，定义过程 $f(L,R)$，依次执行以下两步。

- 若 $P_L > P_R$，则将 $P_L, P_{L+1}, \cdots,P_R$ 的顺序反转，即将它们替换为 $P_R, P_{R-1},\cdots, P_L$。
- 若 $L<R$，则先执行 $f(L,R-1)$，再执行 $f(L+1,R)$。

求执行 $f(1,N)$ 时进行反转操作的总次数，并将结果对 $998244353$ 取模。

## 输入格式

从标准输入读入，格式如下：

> $N$   $P_1$   $P_2$   $\ldots$   $P_N$

## 输出格式

输出答案。

## 样例

### 样例输入 #1

```text
3
3 1 2
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
2
1 2
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
40
4 23 40 37 2 35 33 5 3 16 34 13 14 15 11 10 18 7 26 1 22 21 32 25 12 39 8 19 28 20 17 24 38 31 30 29 36 9 27 6
```

### 样例输出 #3

```text
143250188
```

## 提示

### 样例 1 解释

初始时，$P=(3,1,2)$。各过程的调用顺序如下。

- $f(1,3)$：由于 $P_1>P_3$，执行一次反转，得到 $P=(2,1,3)$。
    - $f(1,2)$：由于 $P_1>P_2$，执行一次反转，得到 $P=(1,2,3)$。
        - $f(1,1)$：由于 $P_1>P_1$ 不成立，不执行反转。
        - $f(2,2)$：由于 $P_2>P_2$ 不成立，不执行反转。
    - $f(2,3)$：由于 $P_2>P_3$ 不成立，不执行反转。
        - $f(2,2)$：由于 $P_2>P_2$ 不成立，不执行反转。
        - $f(3,3)$：由于 $P_3>P_3$ 不成立，不执行反转。

共执行了 $2$ 次反转，因此答案为 $2$。

### 数据范围

- $2 \le N \le 3 \times 10^5$。
- $1 \le P_i \le N$。
- $P$ 是 $(1,2,\cdots,N)$ 的一个排列。
- 所有输入值均为整数。

由 ChatGPT 5 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_arc234_a [ARC234A] Reverse, Recurse

- 作者：wyw1201（UID 1362489）
- 发布时间：2026-12-12 22:38
- 点赞：15
- 原文链接：https://www.luogu.com.cn/article/1l67n2vd

第一次打 ARC，场切了，个人感觉这题是一个很好的思维题。

# 难点

首先显然暴力进行计算贡献是指数级别的，并且难点在于每次操作可能会造成区间翻转，后续的所有子区间的计算都会被影响，我们不能拿原数组的值直接判断。

# 转化 & 计算贡献

注意到这个函数先递归了 $f(l,r-1)$，等价于计算当前区间去掉右端点后的贡献。可以考虑计一个 $rev$ 标记记录当前区间是否被翻转，设 $x$ 和 $y$ 分别为当前区间的原本左端点与右端点元素值。若 $rev$ 为 $0$，则该区间的元素与原来相同，将 $x$ 赋为 $a_l$，$y$ 赋为 $a_r$；若 $rev$ 为 $1$，则该区间被翻转过，将 $x$ 赋为 $a_r$，$y$ 赋为 $a_l$。

现在我们能够正确取得原数组的元素了，该怎么计算贡献呢？这里注意到一个很重要的性质：每次调用 $f(l,r)$ 后，里面的元素一定会变成升序。证明如下：
:::info[证明]
首先显然当 $l=r$ 时区间有序。

假设该命题正确，考虑分两种情况讨论：
#### 情况 1：一开始 $x<y$
不反转，依次执行 $f(l,r-1)$ 和 $f(l+1,r)$，两段区间执行完毕后各自有序，所以两段拼到一起整体有序。

#### 情况 2：一开始 $x>y$
本次进行反转，贡献加一。反转后两端互换，满足左端点元素小于右端点元素，再依次执行两个子递归，同理可得最终区间有序。

最后每次执行会将区间缩短，最后剩下一个数，向上合并后会让区间整体有序。

证毕。
:::

设 $v$ 为该区间的右端点元素值。对于任意一个子区间，如果它的 $x$ 值大于了当前的 $v$，就会产生反转和贡献。我们设 $rk$ 为当前区间里小于 $v$ 元素的数量，$C$ 为当前区间里大于 $v$ 元素的数量，则 $C=r-l-rk$。在区间内，比 $v$ 小的元素不会影响贡献，所以我们只需要考虑比 $v$ 大的 $C$ 个数。又根据引理可知，调用完 $f(l,r-1)$ 后 $[l,r-1]$ 已经升序。我们定义只留大数，最后一个元素为 $v$，前面有 $k$ 个比 $v$ 大的元素的序列形态为形态 A，即此时该序列为满足 $s_1<s_2 \dots <s_k$ 且 $s_1>v$，定义该区间的总贡献为 $a_k$。由于左边所有元素大于 $v$，所以形态 A 本次一定会产生翻转，并贡献加一。本轮翻转后序列变成了 $[v,s_k, \dots ,s_2,s_1]$，执行 $f(l,r-1)$ 对应的序列为 $[v,s_k, \dots ,s_2]$。我们定义这种序列的结构为形态 B，规模为 $k-1$，该区间的总贡献和为 $b_{k-1}$。再执行 $f(l+1,r)$，递归整理后，序列又变成了形态 A，贡献为 $a_{k-1}$，于是得出 $a_k=1+b_{k-1}+a_{k-1}$。再来看形态 B也是同理，执行完 $f(l,r-1)$ 后得到了贡献和为 $b_{k-1}$，再执行 $f(l+1,r)$ 得到贡献和为 $a_{k-1}$，于是得出 $b_k=b_{k-1}+a_{k-1}$。

联立两个式子：

$$
\begin{cases}
a_k=a_{k-1}+b_{k-1}+1\\
b_k=a_{k-1}+b_{k-1}
\end{cases}
$$

可以发现 $a_k-b_k=1$。\
也就是 $b_{k-1}=a_{k-1}-1$。\
代回得 $a_k=2a_{k-1}$。\
观察 $k=1$ 时的情况，进行了一次翻转，$a_1=1$。\
所以通项：\
$a_k=2^{k-1}$。

回到原区间可以得出当 $C=0$ 时贡献为 $0$，否则贡献为 $2^{C-1}$。

# 代码实现

可以通过树状数组维护排名，并用双指针模拟区间的左右端点，提前预处理出二的幂。\
时间复杂度 $\mathcal{O}(n \log n)$。\
代码如下
```cpp
#include<bits/stdc++.h>
#define lowbit(x) (x&-x)
#define mod 998244353
using namespace std;
int n,a[300005],s[300005];
long long p[300005],ans;
void add(int x,int k){//树状数组板子
	while(x<=n){
		s[x]+=k;
		x+=lowbit(x);
	}
}
int query(int x){
	int sum=0;
	while(x){
		sum+=s[x];
		x-=lowbit(x);
	}
	return sum;
}
int main(){
	scanf("%d",&n);
	for(int i=1;i<=n;i++)scanf("%d ",a+i),add(a[i],1);
	p[0]=1;
	for(int i=1;i<=n+1;i++)p[i]=p[i-1]*2ll%mod;//预处理
	int l=1,r=n;
	bool flag=false;
	while(l<r){
		int x,y;
		if(!flag){//更新标记
			x=a[l];
			y=a[r];
		}
		else{
			x=a[r];
			y=a[l];
		}
		int m=r-l;
		if(x<y){
			int rk=query(y)-1;//得到排名
			if(rk<m)ans=(0ll+ans+p[m-rk-1])%mod;//累加贡献
			add(y,-1);//删除右端点
			if(!flag)r--;//缩短区间
			else l++;
		}
		else{//同理
			ans=(ans+1ll)%mod;//翻转一次
			int rk=query(x)-1;
			if(rk<m)ans=(0ll+ans+p[m-rk-1])%mod;
			add(x,-1);
			flag^=1;
			if(!flag)r--;
			else l++;
		}
	}
	printf("%lld",ans%mod);
	return 0;
}
```

# 总结

本题是一个很好的思维转化题，希望这篇题解对大家有帮助，有问题随时评论区问我。

---

### 题解 2：题解：AT_arc234_a [ARC234A] Reverse, Recurse

- 作者：majingxuan123（UID 1191031）
- 发布时间：2026-11-25 20:32
- 点赞：11
- 原文链接：https://www.luogu.com.cn/article/whlytj00

第一场 ARC！

教大家如何不会证明任何性质的情况下通过本题。

首先先打一个暴力。

:::info[暴力]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+10;
int n,p[N];
int f(int l,int r){
    if(l==r)return 0;
    int cnt=0;
    if(p[l]>p[r])reverse(p+l,p+r+1),cnt++;
    return f(l,r-1)+f(l+1,r)+cnt;
}
int main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>p[i];
    cout<<f(1,n)<<'\n';
    return 0;
}
```
:::

观察题目，不难发现，进行 $f(l,r)$ 操作后，$p_l,p_{l+1},\dots,p_r$ 已经排好序，暴力验证一下，是对的。

发现依旧很难做啊，于是我们就暴力的拆借一下这个 $f(l,r)$。

- $f(l,r)$ 的翻转保证了 $p_l<p_r$。
- $f(l,r)$ 的 $f(l,r-1)$ 已经把 $p_l,p_{l+1},\dots,p_{r-1}$ 排好序。
- $f(l,r)$ 的 $f(l+1,r)$ 就相当于把 $p_r$ 插进一个递增的序列中所需的翻转次数。

不妨假设递增序列为 $a_1,a_2,\dots,a_m$，若把 $p_r$ 插进去，序列变成 $a_1,a_2,\dots,a_{k-1},p_r,a_k,\dots,a_m$。

那么对于前 $k-1$ 个数，肯定不会翻转，因为他们都小于 $a_r$，于是问题变成把 $a_r$ 从最后放在全部大于 $a_r$ 的长度为 $m-k+1$ 的递增序列的前面所需的翻转次数。

然后我们又束手无策了，这个东西怎么做？没事我们有暴力啊！显然这个东西只跟数字的相对大小有关，所以我们打表，对于每个 $n$，构造序列 $2,3,4,\dots,n,1$，求出答案，发现答案恰好为 $2^{n-2}$。

于是我们就可以写出 $O(n^2)$ 代码。

:::info[$O(n^2)$ 代码]

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+10,P=998244353;
int n,p[N],q[N];
int f(int l,int r){
    if(l==r)return 0;
    int cnt=0,res=0;
    if(p[l]>p[r])reverse(p+l,p+r+1),cnt++;
    for(int i=l+1;i<r;i++)
        if(p[i]>p[r])res++;
    return (f(l,r-1)+(res?q[res-1]:0)+cnt)%P;
}
int main(){
    q[0]=1;
    cin>>n;
    for(int i=1;i<=n;i++)cin>>p[i],q[i]=q[i-1]*2%P;
    cout<<f(1,n)<<'\n';
    return 0;
}
```
:::

测一下 $n=40$ 的那个点，发现过了，于是结论也是对的。

瓶颈在翻转操作，我们可以发现，每次做 $f(l,r-1)$ 的时候，就是把当前最前面或者最后面的删除掉，然后查询剩下的数中大于 $a_r$ 的有几个，树状数组做一下就好了。

具体来说就是剩下的数在原序列一定是一个区间分布，记录一下区间左右端点和翻转情况就可以了。

时间复杂度：$O(n\log n)$。

:::info[AC 代码]
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=3e5+10,P=998244353;
int n,p[N],q[N];
int c[N];
void add(int x,int y){
	while(x<=n){
		c[x]+=y;
		x+=x&(-x);
	} 
}
int ask(int x){
	int res=0;
	while(x){
		res+=c[x];
		x-=x&(-x);
	}
	return res;
}
int f(int l,int r,int h,int t){
	if(l==r)return 0;
	int cnt=0,res=0;
	if(p[h]>p[t])swap(h,t),cnt++;
	add(p[t],-1),res=ask(n)-ask(p[t]);
	if(h<t)t--;else t++;
	res=(f(l,r-1,h,t)+(res?q[res-1]:0)+cnt)%P;
	return res; 
}
int main(){
	cin>>n;
	q[0]=1;
	for(int i=1;i<=n;i++)
		cin>>p[i],q[i]=2*q[i-1]%P,add(i,1);
	cout<<f(1,n,1,n)<<'\n';
    return 0;
}
```
:::

其实那些结论都可以用归纳法证明，但是猜结论也是做题种的好方法呢！

---

### 题解 3：扫描线好题

- 作者：osmium_dust（UID 1122046）
- 发布时间：2026-11-23 18:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/63ikr70r

### 前言

这是我。

![rating](https://atcoder.junah.dev/v2/generate_badge?name=dust_osmium)

显然我打这个没啥用，没到分数线呢。为什么我要打这个呢？因为听同机房的同学说有个隔壁学校的巨佬也打这个：

![rating](https://atcoder.junah.dev/v2/generate_badge?name=bjt123)

偷看了 ranking 发现这个巨佬几分钟切了 A，我不想被按在地上，所以我只好点进去随机看题。发现 A 题确实很可做。赛时会了，做掉了。

## 讲解

### 猜想
直接暴力做肯定不行。我们记 $T(x)$ 为计算 $f(l,l+x)$ 所需的暴力时间复杂度。则 $T(x)=2T(x-1)+O(x)$，$T(1)=O(1)$。但是如果我们暴力计算第一个操作，把另一个操作的贡献预处理下来，并且维护一个是否翻转的标签，则复杂度变成了 $T(x)=T(x-1)+O(1)$，总复杂度是 $T(n-1)+F = O(n)+F$，其中 $F$ 函数是预处理所有 $f(l+1,r)$ 贡献的总复杂度。

### 观察

首先我们观察这个 $f(l,r)$。大概猜测一下他可能是对这一段区间排序的意思。然后考虑用数学归纳法证明一下：

显然 $f(l,l+1)$ 是一个排序的过程。

然后我们知道 $f(l,l+x)$ 是排序，证明 $f(l,l+x+1)$ 是排序。

我们先不考虑开始的那一次 flip，如果直接对一个序列的 $[l+1,r]$ 排序，那么只有第一个位置是无序的。但是前面经历过一次对 $[l,r-1]$ 的排序。所以第一个位置至多是序列中第二小的数字。第一个位置最小刚好有序。第一个位置为第二小当且仅当序列中最小的数字在最后，因为前面也是有序的。

问题是这种情况不会发生，因为第一步 flip 保证了最小元素不在最后。

所以 $f(l,l+x)$ 一定是排序的过程。

### 计算

自然地想到对第一步操作递归计算，第二步操作直接计算。这样复杂度就从 $T(x)=2T(x-1)+O(1)$ 变成了 $T(x)=T(x-1)+F$ 的了，其中 $F$ 是直接计算第二步递归所需的复杂度。第二部可以直接计算操作方案数量是因为 $[l,r-1]$ 已经是有序的。所以后面的第二步操作数量只跟 $a_r$ 前面有多少个 $a_i$ 比他大有关，用离线二维数点可以做到 $O(n\log n)$。

然后考虑预处理这个操作数量。记前面有序，比他大的数量为 $x$ 时的总操作数量为 $g_x$。

先拿个小样例模拟一下 $g_3$。

$$
a,a+2,a+3,a+4,a+1\\a,a+1,a+4,a+3,a+2
$$

flip 之后，$a+3$ 对前面应计算一个逆序对，$a+2$ 计算两个，还有最外面一层。大概推广一下发现对所有的 $i>1$，都有：

$$
g_i=1+\sum_{j=1}^{i-1}g_j
$$

显然 $g_1=1$。

直接预处理 ~~，或者肉眼观察发现这个其实就是 $\sout{ 2^{i-1} }$~~ 即可。

### 实现

我们直接模拟递归第一个，第二个按照前面有几个比他大的快速计算贡献。

注意每个位置都需要特判左右需不需要反转，然后对答案造成这个贡献。当且仅当这个左右大小关系和上个区间的不同（因为上个区间是反转过的），拿个变量记录就好。

### 复杂度分析
二维数点时间复杂度是 $O(n\log n)$ 的。递归的复杂度是 $T(n)=T(n-1)+O(1)$ 的，容易解得 $T(n)=O(n)$。所以总复杂度是 $O(n\log n)$ 的。

## 后话

祝大家 NOIP 2026 rp++！

---

### 题解 4：题解：AT_arc234_a [ARC234A] Reverse, Recurse

- 作者：my_dream666（UID 1636464）
- 发布时间：2026-12-01 16:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/e9jeni9j

## 前言

很好的一道递推题，但我并不明白为什么过了这么多人。[题目传送门](https://www.luogu.com.cn/problem/AT_arc234_a)，[AtCoder 题目传送门](https://atcoder.jp/contests/arc234/tasks/arc234_a)。

## 做法

模拟一下题意，如果 $a_1>a_n$，那么交换它们，继续递归下去，这个本质相当于在排序。因此做完 $f_{l,r}$ 后，$a_l\sim a_r$ 是有序的状态。

对于 $f_{l,r}$，将 $a_l\sim a_r$ 映射成一个排列，从 $f_{l,r-1}$ 出来后，序列相当于：

$$
1,2,\cdots x-1,x+1\cdots,n,x
$$

我们肯定需要考虑这个特殊序列 $G(n,x)$ 的交换次数。

- $x>1$，那么 $1$ 不需要与 $x$ 交换，然后递归到 $f_{1,n-1}$ 处理，由于 $f_{1,n-1}$ 是有序的，因此贡献为 $0$。那么只需考虑 $f_{2,n}$ 的贡献，重新映射成排列后，问题变成 $G(n-1,x-1)$，因此 $G(n,x)=G(n-1,x-1)$。

- $x=1$，序列肯定需要翻转，于是变成：
  
  $$
  1,n,n-1\cdots,2
  $$

  再考虑这个特殊序列的方案数 $H(n)$。$1$ 不需要与任何数交换，因此递归到 $f_{1,n-1}$ 处理，这时方案数为 $H(n-1)$。
  
  出来后，序列变为 $1,3,4,\cdots n-1,n,2$，递归到 $f_{2,n}$ 处理，这时的方案数为 $G(n-1,1)$。因此有 $H(n)=H(n-1)+G(n-1,1)$，于是：

  $$
  \begin{aligned}
    G(n,1)&=H(n)+1\\
    &=H(n-1)+G(n-1,1)+1\\
    &=(G(n-1,1)-1)+G(n-1,1)+1\\
    &=2G(n-1,1)
  \end{aligned}
  $$

  初始时有 $G(2,1)=1$，于是有公式：$G(n,1)=2^{n-2}$。

再结合 $x>1$ 的情况，可以得到 $G(n,x)=2^{n-x-1}$，需要特判 $G(n,n)=0$。

现在考虑原序列怎么做。

- 如果 $a_1<a_n$，那么递归到 $f_{1,n-1}$ 进一步处理，这时可以快速计算 $f_{2,n}$。
  
  求出 $a_n$ 在排序后的 $a_2\sim a_n$ 的排名 $k$，那么 $f_{2,n}=G(n,k)$。

- 如果 $a_1>a_n$，需要将序列翻转，然后递归到 $f_{1,n-1}$ 处理的实际上为：
  
  $$
  \operatorname{rev}(a_2,a_3\cdots a_n)
  $$

  这时需要推导 $\operatorname{rev}(b_1,b_2\cdots b_n)$ 的 $f^\prime_{1,n}$ 与 $f_{1,n}$ 的关系。

  - $b_1<b_n$，这时将 $\operatorname{rev}(b_1,b_2\cdots b_n)$ 翻转回去了，因此 $f^\prime_{1,n}=f_{1,n}+1$。
    
  - $b_1>b_n$，这时并不翻转。不妨考虑以 $\operatorname{rev}(b_1,b_2\cdots b_n)$ 为基准，那么 $b_1,b_2\cdots b_n$ 就是要翻转的，因此可以得到 $f_{1,n}=f^\prime_{1,n}+1$，即 $f^\prime_{1,n}=f_{1,n}-1$。
  
  回到这里，只需递归求出 $f_{2,n}$，$\pm 1$ 的贡献判断 $a_{2}$ 与 $a_n$ 的大小关系即可（注意需要 $n>2$）。

  递归出来后，相当于 $a_2\sim a_n$ 排好序在前面，$a_1$ 在最后面，求出 $a_1$ 在当前序列的排名 $k$，贡献为 $G(n,k)$。

  综上，$f_{2,n}$ 的贡献递归下去处理，只需将 $G(n,k)+1\pm 1$ 的贡献累加进答案即可，$a_2<a_n$ 贡献 $1$，否则贡献 $-1$，那个固定的 $+1$ 是翻转 $a_1\sim a_n$ 的代价。

因此只需求出排名即可，树状数组在递归时简单维护，代码很好写：

:::info[code]

```cpp
#include<cstdio>
#include<algorithm>
# define lowbit(x) (x&-x)
using namespace std;
const int N=3e5+10;
const int mod=998244353;

int n,a[N],pw[N],ans;
struct BIT
{
    int b[N];
    inline void update(int x) {while(x<=n) b[x]++,x+=lowbit(x);}
    inline int query(int x) {int sum=0;  while(x) sum+=b[x],x-=lowbit(x);  return sum;}
}B;

inline void MOD(int &x) {if(x>=mod) x-=mod;}

void dfs(int l,int r)
{
    if(l==r) return B.update(a[l]);
    int x;
    if(a[l]<a[r]) dfs(l,r-1),x=a[r];
    else dfs(l+1,r),x=a[l],MOD(ans+=1+(r-l+1>2)*(a[l+1]<a[r]?1:-1));
    int rk=B.query(x);  B.update(x);
    if(rk<r-l) MOD(ans+=pw[r-l+1-rk-2]);
}

int main()
{
    scanf("%d",&n);  pw[0]=1;
    for(int i=1;i<=n;i++) scanf("%d",&a[i]),MOD(pw[i]=pw[i-1]<<1);
    dfs(1,n);  printf("%d\n",ans);
    return 0;
}
```

:::

---

### 题解 5：奶龙可爱捏😊

- 作者：BGM114514（UID 705058）
- 发布时间：2026-11-26 17:23
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/7lumf9ap

~~我来水社贡辣。~~

### 题意

感觉题目已经够形式化了，所以这里就不总结啦。

## 做法
拿到题目发现完全无法下手啊，但是看到两个关键的要素：逆序则翻转/交换，以及递归操作。

看到这两个条件同时出现要有警觉，因为这意味着操作完后的序列会出现一定特征。在本题中的体现就是**进行完 $f(L,R)$ 后区间 $[L,R]$ 按照升序排序**。

::::info[证明]
考虑归纳证明。

显然当 $L=R$ 时结论成立。

当 $L<R$ 时，假设结论对于 $[L,R-1]$ 和 $[L+1,R]$ 同时成立，那么模拟这个过程：

1. 如果 $P_L>P_R$，那么翻转区间。此时 $P_R$ 不可能是区间的最小值。
2. 对 $[L,R-1]$ 操作（升序排序）。此时 $P_L$ 为区间最小值，即最小值已归位。
3. 对 $[L+1,R]$ 操作。此时由于最小值已经归位，故整个区间已经被排序。
::::

但是光靠这个性质仍然无法进行统计。

每次都需要递归两个区间，如果能省去其中一次递归就可以保证复杂度。

考虑到操作结果的特殊性，以及递归的两个区间有相当一部分是重合的，我们猜测**后进行的那一次（即区间 $[L+1,R]$）容易计算**。

考虑如何刻画 $f(L,R-1)$ 进行完毕后区间 $[L+1,R]$ 的特征。

为了方便描述，不妨设区间 $[L,R]$ 的长度为 $len=R-L+1$，其包含的元素恰好为 $1\sim len$。

设翻转后的 $P_R=x$。

容易发现区间 $[L+1,R]$ 一定长成这样：

$$(2,3,4,\cdots,x-1),(x+1,x+2,\cdots,len),x$$

括号中的数字可能有，因为区间短的时候不一定有这样的结构。

可以知道 $f(L+1,R)$ 一定不会对第一个括号中的内容进行操作，因此忽略掉第一个括号中的内容。

任务变成了计算形如 $(2,3,\cdots,i),1$ 这样的区间的翻转次数，其中 $i$ 表示这个区间的长度，手摸一下可以发现这个东西的翻转次数 $f_i=2^{i-2}$，$f_1=0$。

::::info[证明]
显然有 $f_1=0,f_2=1$。

下设 $i\ge 3$。

首先进行 $1$ 次翻转，变成 $1,(i,i-1,\cdots,2)$。

对 $[1,i-1]$ 进行操作，容易发现翻转次数实际上就是 $f_{i-1}-1$，因为 $f_{i-1}$ 描述的序列翻转一下就是它了。

此时变成了 $1,(3,4,\cdots,i),2$。

发现 $[2,i]$ 的次数就是 $f_{i-1}$。

于是 $f_i=1+(f_{i-1}-1)+f_{i-1}=2f_{i-1}=2^(i-2)$。
::::

到这里已经做得差不多了，由于是单侧递归，所以第一个括号中数的数量 $num$ 可以在计算 $[L,R-1]$ 时顺便用树状数组求出，然后区间整体对答案的贡献就是 $f_{len-num}$。

### Code
有一种比较好的实现方法，就是使用 `std::vector` 自带的 `iterator` 和 `reverse_iterator`，这样可以避免恶心的分类讨论，只要把函数重载一遍就可以了，两种迭代器类型转换时注意会向 `end()` 或 `rend()` 偏移 $1$。

[AC 记录](https://atcoder.jp/contests/arc234/submissions/81090478)

::::success[AC Code]
```cpp
#include<bits/stdc++.h>
using namespace std;

using ll=long long;
using iter=vector<int>::iterator;
using riter=vector<int>::reverse_iterator;
const int N=3e5+5,mod=998244353;
int n,f[N];
int ans;
vector<int> p;
struct BIT{
    int t[N];
    void update(int pos){for(;pos<=n;pos+=(-pos)&pos)t[pos]++;}
    int query(int pos){
        int res=0;
        while(pos)res+=t[pos],pos-=pos&(-pos);
        return res;
    }
}tr;
void solve(riter L,riter R);
void solve(iter L,iter R){
    if(L==R)return tr.update(*R);
    int len=R-L+1;
    if(*L>*R){
        ans++;
        riter newL=make_reverse_iterator(R);newL--;
        riter newR=make_reverse_iterator(L);newR-=2;
        solve(newL,newR);
        ans+=f[len-tr.query(*L)];ans%=mod;
        tr.update(*L);
    }else{
        iter newL=L,newR=R-1;
        solve(newL,newR);
        ans+=f[len-tr.query(*R)];ans%=mod;
        tr.update(*R);
    }
}
void solve(riter L,riter R){
    if(L==R)return tr.update(*R);
    int len=R-L+1;
    if(*L>*R){
        ans++;
        iter newL=R.base();newL--;
        iter newR=L.base();newR-=2;
        solve(newL,newR);
        ans+=f[len-tr.query(*L)];ans%=mod;
        tr.update(*L);
    }else{
        riter newL=L,newR=R-1;
        solve(newL,newR);
        ans+=f[len-tr.query(*R)];ans%=mod;
        tr.update(*R);
    }
}
signed main(){
    ios::sync_with_stdio(false);
    cin.tie(0),cout.tie(0);
    cin>>n;
    p.resize(n);
    for(int i=0;i<n;i++)cin>>p[i];
    f[2]=1;
    for(int i=2;i<n;i++)f[i+1]=2*f[i]%mod;
    solve(p.begin(),prev(p.end()));
    cout<<ans<<endl;
    return 0;
}
```
::::

---

### 题解 6：题解：AT_arc234_a [ARC234A] Reverse, Recurse

- 作者：sonny2011（UID 1438493）
- 发布时间：2026-11-26 16:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/r2prg9gz

首先看到这个过程，我们猜测在经过一个区间，退出的时候区间是有序的，证明的话我们通过归纳，进入这个区间的时候如果最右边的大于最左边的就交换，那最右边的一定不是最小的，那根据归纳假设，先排前 $n - 1$ 个，再排后 $n - 1$ 个，然后一定是有序的。

然后我们去感受一下整个过程，首先我们会先执行 $f(1,n) \cdots f(1,1)$，然后退出的时候，加上了第二个，再慢慢向后加。

于是，我们感受一下这个过程，就是在前面一段有序的序列上，在最后加上另外一个继续操作。

根据上面的过程，我们在加上这个后，向左走是没用的，有用的只有向右的，直到某一个位置大于新加的数的时候，会发生一次反转，然后离散化之后这一段就变成了
$$
1 , n , n - 1 \cdots 3 , 2
$$
也就是说我们需要求出这种序列的贡献。

对于这种序列，长为 $n$ 的会消耗的步数记为 $f_n$，首先我们先递归前 $n - 1$ 个，形态是不变的，也就是操作 $f_{n - 1}$ 次，然后序列变成
$$
1 , 3 , 4 , \cdots n - 1 , n , 2
$$
我们发现，递归后 $n - 1$ 个时，先反转，然后形态还是一样的，于是我们得到递推式
$$
f_n = 2 f_{n - 1} + 1
$$
于是，我们先用文艺平衡树维护前 $n$ 次操作，然后用树状数组求前面有几个比它大的即可。

时间复杂度 $O(n \log n)$。
## AC Code
```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
#define uint unsigned int
#define ull unsigned long long
#define lll __int128
#define ld long double
#define pb push_back
#define mk make_pair
#define ppcnt __builtin_popcountll
bool ST;
const ll mod=998244353;
ll read()
{
    ll k=0,f=1;char c=getchar();
    while(c<'0'||c>'9'){if(c=='-')f=-1;c=getchar();}
    while(c>='0'&&c<='9')k=k*10+c-'0',c=getchar();
    return k*f;
}
void write(string s){for(char c:s)putchar(c);}
int St[100],Top;
void write(int x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
void write(ll x)
{
    if(x==0){putchar('0');return;}
    if(x<0)putchar('-'),x=-x;
    Top=0;while(x)St[++Top]=x%10,x/=10;
    while(Top)putchar('0'+St[Top--]);
}
int n,a[300010];
struct BIT
{
    #define lowbit(x) (x&(-x))
    int t[300010];
    void updata(int x,int d)
    {
        while(x<=n)
        {
            t[x]+=d;
            x+=lowbit(x);
        }
    }
    int query(int x)
    {
        int res=0;
        while(x)
        {
            res+=t[x];
            x-=lowbit(x);
        }
        return res;
    }
    int query(int l,int r){return query(r)-query(l-1);}
    #undef lowbit
}bit;
ll f[300010];
namespace FHQ_Treap
{
    struct Node
    {
        int ls,rs,num,key,sz,tag;
    }t[300010];
    int root=0,cnt=0;
    int newnode(int x)
    {
        int p=++cnt;
        t[p].num=x;
        t[p].ls=t[p].rs=t[p].tag=0;
        t[p].sz=1;
        t[p].key=rand();
        return p;
    }
    void push_up(int p){t[p].sz=t[t[p].ls].sz+t[t[p].rs].sz+1;}
    void push_down(int p)
    {
        if(t[p].tag)
        {
            swap(t[p].ls,t[p].rs);
            t[t[p].ls].tag^=1;
            t[t[p].rs].tag^=1;
            t[p].tag=0;
        }
    }
    void split(int p,int d,int &l,int &r)
    {
        if(!p)
        {
            l=r=0;
            return;
        }
        push_down(p);
        if(t[t[p].ls].sz+1<=d)
        {
            l=p;
            split(t[p].rs,d-t[t[p].ls].sz-1,t[p].rs,r);
        }
        else
        {
            r=p;
            split(t[p].ls,d,l,t[p].ls);
        }
        push_up(p);
    }
    int merge(int l,int r)
    {
        if(!l||!r)return l+r;
        push_down(l);
        push_down(r);
        if(t[l].key<t[r].key)
        {
            t[l].rs=merge(t[l].rs,r);
            push_up(l);
            return l;
        }
        else
        {
            t[r].ls=merge(l,t[r].ls);
            push_up(r);
            return r;
        }
    }
    void insert(int x)
    {
        int p=newnode(x);
        root=merge(root,p);
    }
    void reverse(int l,int r)
    {
        int pl,pr,p,pp;
        split(root,r,pp,pr);
        split(pp,l-1,pl,p);
        t[p].tag^=1;
        root=merge(merge(pl,p),pr);
    }
    int query(int x)
    {
        int l,r,p;
        split(root,x,p,r);
        split(p,x-1,l,p);
        int res=t[p].num;
        root=merge(l,merge(p,r));
        return res;
    }
}using namespace FHQ_Treap;
bool ED;
int main()
{
    std::ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
    f[0]=0;
    for(int i=1;i<=300000;++i)f[i]=(f[i-1]*2+1)%mod;
    n=read();
    for(int i=1;i<=n;++i)a[i]=read(),insert(a[i]);
    ll ans=0;
    for(int i=n;i>=1;--i)
    {
        if(query(1)>query(i))
        {
            ans++;
            reverse(1,i);
        }
    }
    for(int i=1;i<=n;++i)a[i]=query(i);
    bit.updata(a[1],1);
    for(int i=2;i<=n;++i)
    {
        int res=bit.query(a[i]+1,n);
        if(res)(ans+=f[res-1]+1)%=mod;
        bit.updata(a[i],1);
    }
    write(ans);
    cerr<<"\ntime used: "<<1.0*clock()/CLOCKS_PER_SEC*1000<<"ms\n";
    cerr<<"memory used: "<<abs(&ST-&ED)/1024.0/1024.0<<"mb";
    return 0;
}
```

---

