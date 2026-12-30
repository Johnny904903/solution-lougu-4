# AT_arc129_c [ARC129C] Multiple of 7

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 逆元, 随机化, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc129_c

## 题目描述

给定一个整数 $N$。

请你构造一个只包含 `1`、`2`、$\cdots$、`9` 的字符串 $s$，满足以下条件：

- $s$ 的长度 $|s|$ 不超过 $10^6$。
- 满足下述条件的整数对 $(l, r)$ 的个数恰好为 $N$，其中 $1 \leq l \leq r \leq |s|$：
  - 取出 $s$ 的第 $l$ 个字符到第 $r$ 个字符组成的子串，将其视为一个数时，这个数能被 $7$ 整除。

此外，根据本题的限制条件，可以证明一定存在解。

## 输入格式

输入为以下格式，从标准输入读取：

> $N$

## 输出格式

请输出满足条件的字符串 $s$。如果有多个满足条件的答案，输出任意一个均可。

## 样例

### 样例输入 #1

```text
2
```

### 样例输出 #1

```text
142
```

### 样例输入 #2

```text
3
```

### 样例输出 #2

```text
77
```

## 提示

## 限制

- $1 \leq N \leq 10^6$
- 输入的值均为整数

## 样例解释 1

满足条件的有 $2$ 个区间 $(l, r)$，分别为 $(1,2)$ 和 $(2,3)$。

## 样例解释 2

满足条件的有 $3$ 个区间 $(l, r)$，分别为 $(1,1)$、$(2,2)$ 和 $(1,2)$。

由 ChatGPT 4.1 翻译

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：Teddy2013（UID 1248764）
- 发布时间：2026-07-22 17:20
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/chidvdb8

## [题目传送门](https://www.luogu.com.cn/problem/AT_arc129_c)

题目大意为：构造一个字符串 $s$ ，使得其所有子串刚好有 $n$ 个能被 $7$ 整除。

打个比方，有一个字符串 $ S= \text{1421} $ ，那么，在所有 $(1,1)$ ， $(1,2)$ ， $(1,3)$ ， $(1,4)$ ， $(2,2)$ ， $(2,3)$ ， $(2,4)$ ， $(3,3)$ ， $(3,4)$ ， $(4,4)$ 这些区间中，满足条件的有 $4$ 个区间，分别是 $(1,2)$ ， $(1,4)$ ， $(2,3)$ ， $(3,4)$ 。

但是，这道题 __如果有多个满足条件的答案，输出任意一个均可__，所以，我们只用最简单的构造就行啦！那么，最简单的：既然是 $7$ 的倍数，所以我们就可以直接用 $7$ 来主导。

比如上面那个例子，我们就用 $S=\text{7767}$ 来代替 $ S= \text{1421} $ ，是不是瞬间就简单的多了。

接下来，就是找规律了：

相信大家不难发现，如果有 $N=1/3/6/10$ 这样，存在 $x > 0$ 使得 $N=x \times (x-1) \div 2$ ，那无疑是最简单的，有解 $S=77 \dots 7$ 。然后呢，剩下的就是像 $N=4/5/9/16 $ 这种由两个或者多个简单的 $x \times (x-1) \div 2$ 加起来的 $N$ ，我们就可以令 $S=77 \dots 7677 \dots 7$（注： $6$ 可替换为别的数字），这样由几堆 $7$ 中间夹着几个数的形式，其实也很简单。
```
for(int i=ceill(sqrt(n*2));i>0;i--){
		while(i*(i+1)/2<=n)q.push(i),n-=i*(i+1)/2;
    //每个数有可能被多个i*(i+1)/2计算，所以这里是while而不是if，比如是5，很明显是1+1+3吧，1会被算2次
    }
```
~~难道这道题这么简单，这是青色的吗？~~

可是，中间夹着的几个数没有要求吗？

这也正是这道题值这个颜色的原因。比较暴力的，就比如大佬 [EuphoricStar](https://www.luogu.com.cn/user/275273) 的做法，随机化这个值，然后检查是否合法，这之所以是对的，就是因为答案的 $S$ 其实并不大，所以时间复杂度是对的，如果是比赛的话能想到这样就可了。

但我想讲的是，我们设一个区间 $(l,r)$ 满足 $1\le l\le r\le N$ 那么它的值是字符串 $S$ 中 第 $l$ 到第 $r$ 个字符组成的字符串形成的数。比如说 $S=7577477$ 那么对于区间 $(2,4)$ 的值就是 $747$ 。那么我们怎么判这个值是7的倍数呢？其实这里用到的是前缀和的思想，还是 $S=7577477$ ，我们把区间 $(2,4)$ 变成区间 $(1,4)$ 减去区间 $(1,1)$ 就是我们想要的答案了；然后，我们想，如果 $x=7$ 是 $y=7477$ 的后缀，两个数模 $7$ 结果一样，那这个区间就能被 $7$ 整除。

回到这道题，我们假设答案有两个被 $7$ 夹在中间得数的位置 $l,r$ 对应的数为 $a,b$ ，要使答案合法并简单，那就要让这个区间的值不能被 $7$ 整除，我们简化一下，字符串中的 $7$ 可以替换成 $0$ ，因为在模 $7$ 前减去一个 $7$ 的倍数，模完后结果不变，这就变成了让 $(a \times 10^l + b \times 10^r) \bmod 7 \ne 0$ ，然后稍微打个表，顺序无所谓，只要满足上式就行。

需要注意这种方法仅限于你能用不超过 $7$ 个 $x \times (x+1)$ 表示出这个数，因为 $10$ 的整数次方乘以一个常数模 $7$ 只能有 $6$ 种情况，如果有模完是 $0$ 的，就会让答案加，变复杂，但是所有数据范围以内数都能够做到被 $6$ 个及以下个 $x \times (x-1)$ 表示出来，所以就不用担心啦！

## AC code
```
#include<bits/stdc++.h>
using namespace std;
int n;
int d[6] = {2, 3, 1, 5, 4, 6};//打表内容
int main() {
	ios::sync_with_stdio (false);
	cin.tie (nullptr);
	cout.tie (nullptr);
//	freopen("number.in","r",stdin);
//	freopen("number.out","w",stdout);
	cin >> n;
	stack <int> q;
	int tot = 0, ss = 0;
	for (int i = ceill (sqrt (n * 2)); i > 0; i--) {
		while (i * (i + 1) / 2 <= n) q.push(i), n -= i * (i + 1) / 2, tot++;
	}
	while (!q.empty()) {
		int x = q.top();
		q.pop();
		ss += x;
		for (int i = 1; i <= x; i++) cout << 7;
		tot--;
		if (tot) cout << d[ss % 6];
		ss++;
    //ss是当前位数，注意到这里是栈，所以是倒序的。
	}
	return 0;
  //完美散花
}
```

---

### 题解 2：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：yu_zi（UID 1757122）
- 发布时间：2026-08-06 17:05
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/ih1jwm3w

## 题目大意

给定一个整数 $N$（$1 \le N \le 10^6$），需要构造一个仅由数字 `1` 到 `9` 组成的字符串 $s$，长度不超过 $10^6$，使得满足以下条件的区间 $(l, r)$ 的个数恰好为 $N$：

- 取出 $s$ 的第 $l$ 个到第 $r$ 个字符组成的子串，将其视为一个十进制整数时，该数能被 $7$ 整除。

题目保证一定有解。

## 分析
### 转化思路：子串整除 $7$ $\Leftrightarrow$ 后缀模值相等
假设一个合法构造的字符串为 $a_1 a_2 \dots a_L$（每个 $a_i \in \{1,\dots,9\}$）。定义后缀数字：

$$
S_i = \overline{a_i a_{i+1} \dots a_L} \quad (\text{十进制})
$$

及其模 $7$ 的余数：

$$
s_i = S_i \bmod 7,\qquad s_{L+1} = 0\ (\text{空串})
$$

区间 $[l, r]$ 对应的数字为：

$$
\operatorname{num}(l,r) = \frac{S_l - S_{r+1}}{10^{L-r}}
$$

由于 $10$ 与 $7$ 互质，该数能被 $7$ 整除当且仅当（也就是说我们可以不考虑 $10$ 的影响）：

$$
S_l \equiv S_{r+1} \pmod 7 \quad\Longleftrightarrow\quad s_l = s_{r+1}
$$

因此问题转化为：构造一个长度为 $L+1$ 的序列 $s[1..L+1]$（$s_{L+1}=0$），使得满足 $1 \le l \le r \le L$ 且 $s_l = s_{r+1}$ 的整数对 $(l,r)$ 的个数恰好为 $N$。

### 统计思路

假设某个余数值 $v$ 在序列中出现了 $c$ 次，那么从这些位置中任选两个不同的位置都能贡献一个合法区间，数量为：

$$
\binom{c}{2} = \frac{c(c-1)}{2}
$$

所有不同余数贡献的区间数之和即为总合法区间数：

$$
\sum_{v} \binom{c_v}{2} = N
$$

于是，问题进一步转化为：将 $N$ 拆分成若干个组合数 $\binom{c}{2}$ 的和，使得总元素个数 $L = \sum c$ 尽可能小（不超过 $10^6$）。

## 构造方法

我们该如何构造 $s$ 数组。

### 贪心拆分

为了使总长度尽可能短，每次应选取尽可能大的 $c$，使得 $\binom{c}{2} \le N$，然后从 $N$ 中减去 $\binom{c}{2}$，重复此过程直到 $N=0$。将每次选择的 $c$ 记录下来，作为一段的长度。

贪心一定有效， 因为组合数 $\binom{c}{2}$ 增长较快，优先选大段可以用更少的元素贡献更多的对数。实际上，对于 $N \le 10^6$，段数最多只有 $3\sim 4$ 段，远小于余数种类数 $7$。

**例：**

- $N=10$：最大可行 $c=5$（$\binom{5}{2}=10$），直接一段 `[5]`。
- $N=11$：$c=5$ 贡献 $10$，剩余 $1$；再取 $c=2$（$\binom{2}{2}=1$），段序列为 `[5, 2]`。

### 填充模值

得到各段长度后，我们构造序列 $s[0..L-1]$（下标从 $0$ 开始，最后补一个 $s[L]=0$）。  
为了让同一段内的元素具有相同的余数值（从而使该段内任意两个位置产生 $\binom{c}{2}$ 个区间），并且不同段之间**不产生额外区间**，必须给不同段分配**互不相同**的余数值。

由于段数 $\le 6$，我们可以使用 $1,2,3,4,5,6$ 这些非零余数分配（代码中从 $1$ 开始，每段递增 $1$，打表容易发现分配的数字小于 $7$ 即可满足构造）。

最后在末尾补上 $s[L]=0$。

## 还原数字串 $a$

得到后缀模值序列 $s$ 后，我们需要还原出每一位的数字 $a_i$。递推关系为（注意数字串长度为 $L$，下标从 $0$ 开始）：

$$
s[i] \equiv s[i+1] + a[i] \times 10^{L-1-i} \pmod 7 \qquad (0 \le i < L)
$$

移项：

$$
a[i] \times 10^{L-1-i} \equiv s[i] - s[i+1] \pmod 7
$$

设 $t = (s[i] - s[i+1]) \bmod 7$。我们需要解出 $a[i] \in \{0,\dots,6\}$（若为 $0$ 则映射为 $7$，因为数字只能是 $1\sim 9$，而 $7 \equiv 0 \pmod 7$）。

**利用乘法逆元：**

在模 $7$ 下，$10 \equiv 3$，$3$ 的逆元是 $5$（因为 $3 \times 5 = 15 \equiv 1$），所以 $10^k$ 的逆元是 $5^k$。于是：

$$
a[i] \equiv t \times 5^{L-1-i} \pmod 7
$$

**代码实现**

由于只有 $7$ 种可能，我们可以直接枚举 $d = 0 \dots 6$，寻找满足 $d \times 10^{L-1-i} \equiv t \pmod 7$ 的 $d$ 即可。若 $d=0$ 则令 $a[i]=7$，否则 $a[i]=d$。枚举法常数极小且不会出错。

注意还原时需从右向左遍历（$i = L-1$ 到 $0$），因为需要用到 $s[i+1]$。

## 复杂度分析

- 贪心拆分：每次 $N$ 至少减小一半，迭代次数 $\mathcal O(\log N)$。
- 构造 $s$ 与还原 $a$：只要扫描一遍，总复杂度 $\mathcal O(L)$。
- 由于 $L \le 10^6$，且常数很小，足以在时限内通过。

## 参考代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;

string ans="";
int s[1000005];
vector<int> lens;
int n,l,pos,pos,cur=1,;
signed main(){
    ios::sync_with_stdio(0);
    cin.tie(0), cout.tie(0);
    cin>>n;
    while(n>0){
        int len = 2;
        while(len*(len-1)/2<=n) len++;
        len--;
        lens.push_back(len);
        n -= len*(len-1)/2;
    }
    for (int i=0;i<lens[i];i++) l += lens[i];
    for (int i=0;i<lens.size();i++){
        for (int j=0;j<lens[i];j++) s[pos++] = cur;
        cur++;
    }
    s[l]=0;
    for (int i=l-1;i>=0;i--){
        int t=(s[i]-s[i+1]+7)%7,pow10=1,exp=l-1-i;
        for (int k=0;k<exp;k++) pow10=(pow10*10)%7;
        int val;
        for (int d=0;d<7;d++) {
            if ((d*pow10)%7==t) {
                val = d;
                break;
            }
        }
        if (val==0) val = 7;
        ans.push_back('0'+val);
    }
    reverse(ans.begin(),ans.end());//我们是从右往左构造，需要反转。
    cout<<ans;
    return 0;
}

---

### 题解 3：ARC129C 题解

- 作者：EuphoricStar（UID 275273）
- 发布时间：2023-05-12 22:23
- 点赞：9
- 原文链接：https://www.luogu.com.cn/article/svlst0zz

首先 $\text{7777...777}$（$x$ 个 $7$）对能被 $7$ 整除子串数量的贡献是 $\frac{x(x+1)}{2}$。

把 $n$ 分解成若干 $x_i$ 使得 $\sum\limits_{i=1}^m \frac{x_i(x_i+1)}{2} = n$，表示每段 $x_i$ 个 $7$。怎么把它们组合在一起呢？

一个 naive 的想法是 $\text{77...77a77...77a}$，其中 $a$ 为指定的数。发现怎么指定，中间都会串出一段 $7$ 的倍数。

既然不能指定，那么就随机好了！随机得出每段 $7$ 之间间隔的数，直到合法就输出，可过。

[code](https://atcoder.jp/contests/arc129/submissions/41325672)

---

### 题解 4：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：JustinD（UID 728306）
- 发布时间：2026-07-22 16:52
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/306eics0

### 题解

---

要构造 $N$ 个能被 $7$ 整除的，那直接用 $7$ 来做被整除的数就好了。

不难发现，一个 $7$ 的时候满足条件的有 $1$ 个，两个 $7$ 的时候满足条件的有 $1+2=3$ 个，三个 $7$ 的时候满足条件的有 $1+2+3=6$ 个，**总结一下，当有 $x$ 个 $7$ 的时候一共有 $x(x+1)/2$ 个满足条件的。**

如果 $n$ 不刚好等于 $x(x+1)/2$ 怎么办，就用一个不能被 $7$ 整除的数隔开，比如当 $N=2$ 的时候一个 $7$ 不行，两个 $7$ 连在一起又多了，就可以用两个分开的 $7$，$1+1=2=N$ 刚刚好，**要想把两个 $7$ 分开，中间放一个不能被 $7$ 整除的数就好了。**

注意，**当一个不能被 $7$ 的数被用了 $2+6k$ 次以后就不能再连着用了**，如果你是 $60$ 分大概率是在这中招了。~~我绝对没调半天。~~

最后放上代码。

~~我的代码应该算短的吧。~~

```cpp line-numbers
#include <bits/stdc++.h>
using namespace std;
int n,cnt,a[8]={2,5,6,2,5,6};
int main(){
	cin>>n;
	while(n!=0){
		int i=1;
		for(;i<=n;i++){
			cout<<7;
			n=n-i;
		}i--;
		if(n==0) break;
		if((i-2)%6==0)
			cnt=(cnt+1)%3;
		cout<<a[cnt];
	}
	return 0;
}
```

---

### 题解 5：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：雄关漫道真如铁（UID 1029340）
- 发布时间：2026-07-22 20:58
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/fwm16elv

题目链接：[AT_arc129_c](https://www.luogu.com.cn/problem/AT_arc129_c)

我讨厌构造喵。
## 题目大意
构造一个不含 $\texttt{'0'}$ 且长度不超过 $10^6$ 的数字字符串 $S$，使得它恰好有 $n$ 个子串能够被 $7$ 整除，其中 $1\le n\le 10^6$。
## 大致思路
我们先讲一种看起来像是乱搞的做法。

假设我们有一个十分神奇的数字 $x$，任意一个仅由 $7$ 与 $x$ 拼起来得到的数都不会被 $7$ 整除。那么这个构造想必非常好做了——我们知道，一段长度为 $l$ 的全部由 $7$ 组成的字符串，其对目标子串数的贡献 $f(l)$ 为
$$f(l)=\frac{l(l+1)}{2}$$
所以我们只要每次都找到最大的 $l$ 使得其不大于当前剩余的需求，然后在答案字符串上拼上 $l$ 个 $7$ 和一个 $x$ 就行。之后我们把起着 $x$ 的作用的数字叫做分隔符。按照这种方式构造的字符串可以完美满足所有的要求。
```cpp
void f(int k)
{
    if(k<=0) return;
    int p=1;
    while(p*(p+1)/2<=k) p++;
    p--;
    for(int i=1;i<=p;i++) ans+='7';
    ans+=(x+'0'),f(k-p*(p+1)/2);
}
```
非常可惜，稍加计算就能发现，貌似并不存在这种分隔符。也许大于 $9$ 的数中会有，但也是不好找的。

那么我们该怎么办呢？🤔

**随机**！🤓👆

是的，我们可以通过随机数任意取一个不是 $7$ 的数字拼上去。可这样有个很明显的问题，真正一次拼出正确方案的情况很少，直接输出大概会收获满屏 WA。解决办法不难想到，多交几次即可。~~评测姬：何意味~~。

开个玩笑，我们只要写一个`check()`检查当前解是否可行，如果不可行就再生成一遍就好了。
```cpp
bool check()
{
    int cnt=0;
    for(int i=0;i<ans.size();i++)
        for(int j=i,x=0;j<ans.size();j++) x=(x*10+ans[j]-'0')%7,cnt+=(!x);
    return cnt==n;
}
```
注意这里选择计算余数就好了，不要像个奶龙一样去写高精度。

如此在时间上难道不会爆炸吗？要回答这个问题，我们可以输出答案看看，发现当 $n=10^6$ 时，分隔符居然只有五个！于是可以猜测分隔符的数量总是很少。那只有这么点的话，只要不是运气差到无可救药应该都能过了吧喵？

无解的情况到下面再考虑，~~实则和没考虑好像没什么区别~~。

---

接下来看正解。由于上课时放的题解就是题解区里的，可能出入不是很大喵。

正解其实和我们上面的思路相差不大，构造方案依旧是通过分隔符为界的连续 $7$，唯一较大的区别在于分隔符的选择，不过我们还是从零开始吧。

我们考虑做一个后缀的差分（对数来讲右侧才是低位，故为后缀），设 $S_0=0$，则 $S$ 在区间 $[l,r]$ 内子串的贡献可以转化为
$$[S_r-S_{l-1}\equiv 0]\pmod 7$$
这相当于
$$[S_r\equiv S_{l-1}]\pmod 7$$
注意，从这里开始，下标就从右往左递增了。

接下来看最重要的一个问题——如何确定分隔符的摆放方案？我们知道，两个余数相同的后缀就会产生贡献，而有些贡献对应的区间会跨越分隔符，这个贡献非常难搞，我们是不想要的，因此我们的目标就是通过调整分隔符的放置方案，使得不存在两段 $7$ 所在后缀的余数相同。我们从右往左构造字符串，假设当前的整个字符串的余数为 $r$，长度为 $L$，当前插入的分隔符为 $d$，目标是让整个字符串的余数变成 $v$，那么
$$10^L d+r\equiv v\pmod 7$$
由于 $\gcd(10,7)=1$，故可以通过逆元得到
$$d\equiv (v-r)(10^L)^{-1}\pmod 7$$
不会逆元的可以前往 [OI-Wiki](https://oi-wiki.org/math/number-theory/inverse/) 进一步学习，虽然我也才刚学。那么，只要不重复地选择 $v$（比如从 $1$ 到 $6$ 升序），计算出相应的 $d$ 并接到字符串上就好了。

考虑这种构造方法无解的情况，容易知道后缀 $S_t$ 中的子串对目标子串数的贡献应该是
$$\sum_{i=0}^6\frac{c_i(c_i-1)}{2}$$
其中 $c_i$ 表示在 $S_t$ 中模 $7$ 的余数为 $i$ 的后缀个数。

为什么是这个式子呢？因为如果有两个不同的后缀模 $7$ 的余数相同，不就是它们对 $7$ 同余吗？而所有余数为 $i$ 的后缀中，任意两个不同后缀就可以对答案产生一次贡献，总贡献也就是 $\frac{c_i(c_i-1)}{2}$ 了。

这告诉我们，无解情况当且仅当需要在字符串中放入超过 $7$ 段的 $7$，即我们无法使用不超过 $7$ 个形如 $\frac{c_i(c_i-1)}{2}$ 的数拼出 $n$。再考虑下去就太麻烦了（其实是作者真的写不下去了），所以我们选择意会。注意到每加入一个数，剩余需求都下降得非常快，因此大胆猜测不存在无解的情况，相信之后会有巨佬给出严谨证明喵。

既然必然有解，则逆元实际上也没什么用了，枚举尝试一下即可。
## 最终代码
### 随机数做法
```cpp lines=40
#include<bits/stdc++.h>
using namespace std;
int n;
string ans;
mt19937 rng(time(0));
void f(int k)
{
    if(k<=0) return;
    int p=1;
    while(p*(p+1)/2<=k) p++;
    p--;
    for(int i=1;i<=p;i++) ans+='7';
    int t=rng()%9+1;
    while(t==7) t=rng()%9+1;
    ans+=(t+'0'),f(k-p*(p+1)/2);
}
bool check()
{
    int cnt=0;
    for(int i=0;i<ans.size();i++)
        for(int j=i,x=0;j<ans.size();j++) x=(x*10+ans[j]-'0')%7,cnt+=(!x);
    return cnt==n;
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // freopen("number.in","r",stdin);
    // freopen("number.out","w",stdout);
    cin>>n;
    if(n==0)//模拟赛只给了上界没给下界
    {
        cout<<'1';
        return 0;
    }
    while(true)
    {
        f(n);
        if(check()) break;
        ans="";
    }
    cout<<ans;
    return 0;
}
```
**注意一定要清空`ans`**！！！

不然模拟赛时我就不会只拿 $60\,\text{pts}$ 了喵。Oh no, my points! (；′⌒`)
### 正解
```cpp
#include<bits/stdc++.h>
using namespace std;
const int pw10[7]={1,3,2,6,4,5};//10^i mod 7 的值，可以发现它是循环的
int n,v;
string ans;
inline int stoimod7(string s)//计算当前字符串 mod 7 的值，注意是倒序的
{
    int ans=0;
    for(int i=s.size()-1;i>=0;i--) ans=(ans*10+s[i]-'0')%7;
    return ans;
}
void f(int k)
{
    if(k<=0) return;
    int p=1;
    while(p*(p+1)/2<=k) p++;
    p--,f(k-p*(p+1)/2);
    if(k-p*(p+1)/2)//如果当前不是最右端，需要添加分隔符
    {
        v++;
        int d=-1;
        for(int i=1;i<=9;i++)//枚举寻找合适的 d，保证了肯定有
        {
            if(i==7) continue;
            if((i*pw10[ans.size()%6]+stoimod7(ans))%7==v)
            {
                d=i;
                break;
            }
        }
        ans+=char('0'+d);
    }
    for(int i=1;i<=p;i++) ans+='7';//将当前需要拼上的 7 加入答案
}
int main()
{
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    // freopen("number.in","r",stdin);
    // freopen("number.out","w",stdout);
    cin>>n;
    if(n==0)
    {
        cout<<'1';
        return 0;
    }
    f(n),reverse(ans.begin(),ans.end()),cout<<ans;//由于是递归实现，需要反转
    return 0;
}
```
~~感觉还是乱搞更好一些~~。

时空复杂度就懒得分析了，反正肯定不会超时。

---

### 题解 6：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：sjh0626（UID 1129497）
- 发布时间：2026-07-22 12:00
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/g6758osd

## How
我们发现字符串呈一种多段 $7$ 之间间隔一些数的时候是肯定不劣的。

因为一段长度为 $k$ 的 $7$ 能带来 $\frac{k(k+1)}{2}$ 的贡献，这是平方量级的，通常来说一个小于 $10^6$ 的数最多可以拆分成 $5$ 或 $6$ 段（可以自己跑一遍背包），接下来就是考虑中间间隔的数了。

由于通过同余可以发现在模 $7$ 下，从个位到更高位会有一种循环权值 $1,3,2,6,4,5,\cdots$ 使得这个数每一位乘上它的和模 $7$ 的余数会为这个数的模 $7$ 余数。

那么我们只需要构造每一个间隔的数为其循环权值就可以避免总和会为 $7$ 的倍数（因为最多 $6$ 个间隔）。

其证明同样可以用上述的同余来做，这里不细说（就是类似于前缀和的区别吧，因为每一位对于这个数都会有一个 $10^x$）。
## Code
```cpp
#include<bits/stdc++.h>
#include<bits/extc++.h>
#define ll long long
#define sjh0626s return
#define code 0
#define int ll
#define gp_hasht __gnu_pbds::gp_hash_table
#define PII pair<int,int>
#define all(v) v.begin(),v.end()
using namespace std;
int T=1,sum,x,cnt,p[6]={1,3,2,6,4,5},bel[6]={6,2,3,1,5,4},pp,n;
stack<int>st;
void solve(){
	cin>>x;
	pp=0;
	while(x){
		sum=0;
		while(sum*(sum+1)/2<=x)++sum;
		x-=sum*(sum-1)/2;
		for(int i=1;i<sum;i++){
			st.push(7);++cnt;
		}
		if(x!=0)st.push(bel[(cnt%6)]),pp++;
		cnt++;
	}
	while(!st.empty()){
		cout<<st.top();st.pop();
	}
}
signed main(){
//	freopen("number.in","r",stdin);
//	freopen("number.out","w",stdout);
//	cin>>T;
	while(T--)solve();
	sjh0626s code;
}
```

---

### 题解 7：AT_arc129_c

- 作者：Mo20（UID 448983）
- 发布时间：2023-09-18 17:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5tsnnj07

观前提示：本题解含有本人做题过程中产生的大量可能会带来误解的**错误**思路，请在阅读每个思路后不要被误导了qwq

## 总起
$7$ 的倍数含有一些特殊的性质，举例来说：

- $7$ 的倍数的个位以 $7,4,1,8,5,2,9,6,3,0$ 循环，读者自证不难，不再赘述

- $7$ 的倍数的多位数拥有以下 “优秀” 性质：

1. $\overline{abcdef}\equiv 0 \pmod 7$ 则 $ \vert \overline{ abc } - \overline{def} \vert \equiv 0 \pmod 7$
2. 将 $1.$ 拓展可得 $\overline {a_{1,1} a_{1,2} a_{1,3} a_{2,1} a_{2.2} a_{2,3} \cdots a_{n,1} a_{n,2} a_{n,3}} \equiv 0 \pmod 7$ 则
$\vert \sum_{i=1}^{n}  (-1)^i \times \overline{a_{i,1}a_{i,2} a_{i,3}}\vert \equiv 0 \pmod 7$

证明如下：

众所周知啊 ~~（学过小学奥数的应该都知道吧）~~ 此性质对于 $11,13$ 也有极其类似的形式.

$\because 7 \times 11 \times 13=1001$ 且 $1001 \times \overline{abc} =\overline{abcabc}$

$\therefore \overline{abcabc} \equiv 0 \pmod 7$

$\because \overline{abcdef} = \overline{abc000} + \overline{def} =\overline{abcabc}+\overline{def}-\overline{abc}$

$\therefore \overline{abcdef} \equiv \overline{def} - \overline{abc} \pmod 7$

2.证明类似，不再赘述

- 对于所有的多位数，若它的高位整除于 $7$，那么他同余于他的低位(这里指不整除的几位) (显然对于所有模数这个结论都成立)

## 思路 
 
1. **思路一**

观察到题目给定的 $N$ , 与构造最长长度相同，考虑构造一个每相邻两位都是7的倍数的字符串，同时满足其他长度都不是 $7$ 的倍数，根据这个思路把 $“1~9”$ 分为以下两类

- “142”循环节，“563”循环节，“70”循环节 

- “8”可以进入“142” 循环节而不再出现，“9”可以进入“536”循环节而不再出现

考虑到题目不允许 $0$ 的出现，故暂时舍去 $7$ 的使用

此时易发现无合法构造，由于性质 $3$ 的存在每个长度为偶数的字符串均为 $7$ 的倍数

2. **思路二**

尝试在思路一的基础下改进，列举下长度为 $n$ 的该种字符串有多少对答案

发现答案序列如下，( $n$ 从 $1$ 到 $10$ ): $1,2,4,6,9,12,16,20,25,30$

考虑如何弥补中间的空缺，想要每次使答案 $+1$ 是很正常的思路，考虑是紧接着上次的加还是通过某些数字的间隔重新开“一段”整除段

紧接着字符串根据长度不同需要加不同数字，故尝试分割，此时注意分割的数字应该使得没有答案能够跨分割段产生。

前面的分割段是循环节为 $3$ 的循环段 (假设此时长度刚好为 $3$ 的倍数)， 此时有 $\vert \sum_{i=1}^{n}  (-1)^i \times \overline{a_{i,1}a_{i,2} a_{i,3}}\vert = 0$ 

根据性质 $2$ 接下来应该保持加的字符串的 $\vert \sum_{i=1}^{n}  (-1)^i \times \overline{a_{i,1}a_{i,2} a_{i,3}}\vert \neq 0$ 那么我们用长度为 $6$ 的分割段（保持长度为 $3$ 倍数）和长度为 $3$ 的答案段保证加的字符串不为 $7$ 的倍数 
此时有合法分割段 如 $345445$ 就是一个可以保证不增加答案的情况下改变 $1$ 公差的分割段，但是注意到无法确保长度不为 $3$ 的段的答案贡献，故放弃

3. **思路三**

延续思路二的分割段 $+$ 答案贡献段的构造方式，此时注意到答案贡献段的答案密度（即长度与其答案贡献的比值越高越好，因为这样可以预留更多长度给分割段，但此题对长度没有苛求，故不重要！）考虑一堆连续的 $7$ 密度显然最大，它可以贡献 $ \frac{n(n-1)}{2}$ 的答案！但是为了方便确定分割段，保证答案段为 $3$ 的倍数，分割段为 $6$ 的倍数是一个较好的选择，但是这种构造并不满足所有的 $N$

思考是否能丢弃严苛的分割段零贡献，转而追求和为 $N$。考虑随机化，将分割段随机后统计后缀 $x \bmod 7$ 的个数，希望不反悔以保证线性复杂度。

4. **思路四**

将思路三最后思路剥离出来，考虑只使用一整段的 $7$ 作为主要贡献来源，然后在后续字符中补齐剩余答案。具体来说，统计每个后缀除以 $7$ 的余数，在余数最大（当然不能超出答案）之中随机一个下标并输出其对应的数字取值，更新后缀数组，循环往复。

[code](https://atcoder.jp/contests/arc129/submissions/45746643)

---

### 题解 8：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：laurryble（UID 1529233）
- 发布时间：2026-07-22 18:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/q7k95tk6

介绍一个赛时想到的简单做法。

题意就是让你构造一个能被 $7$ 整除的子串数量为 $N$ 的字符串。

看到这道题时，我先想不如先构造一个全是 $7$ 的满足条件的子串数量不大于 $N$ 的字符串，再逐步改变字符串，减少差值。

后面我在修改字符串时发现由于我们先构造的全是 $7$，我们改后让只有全是 $7$ 的子串能被 $7$ 整除，这样的话我们就可以把字符串分成几份全是 $7$ 的子串，中间隔开不是 $7$ 的，满足条件的子串数量就是这几份全是 $7$ 的子串每份满足条件子串数量之和。

想到这一点后，我们要构造的字符串就是几份 $7$ 连续段每两段之间夹一个不是 $7$ 的数。我们考虑全是 $7$ 的字符串满足条件的子串数量，发现为 $\sum\limits_{i=1}^ni$，$n$ 为字符串长度。因为有长度限制，所以我们往每份尽可能多地放 $7$，直到 $N=0$。

然后我们考虑在每份间放一个数，使得任意两数与其中间那份组成的数不能被 $7$ 整除，且每个数本身也不能为 $7$。如何选数呢？由于份数很小，我们把所有情况都枚举出来，看是否符合要求即可。

**Code**

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n,cnt,k[1000005],q,fp,mp[1000005][15],p,s[1000005],www[1000005],kx[10][5]={{4},{1,8},{5},{2,9},{6},{3}};
string ans[1000005];
void dfs(int t){
	if(fp) return;
	if(t==p-1){
		int ble=0,flag=0;
		for(int i=1;i<p;i++){
			ble=s[i]%7;
			for(int j=i+1;j<p;j++){
				if(j>i+1) ble=(ble*10+s[j-1])%7;
				for(int l=1;l<=k[j];l++){
					ble=(ble*10+7)%7;
				}
				if(ble==0){		
					flag=1;
					break;
				}
				for(int l=0;l<2;l++){
					if(s[j]==kx[ble-1][l]){
						flag=1;
						break;
					}
				}
				if(flag) break;		
			}
			if(flag) break;
		}
		if(flag==0){
			fp=1;
			for(int i=1;i<p;i++){
				www[i]=s[i];
				//cout<<s[i]<<" ";
			}
			//cout<<"\n";
			return;
		}
		return;
	}
	for(int i=1;i<=9;i++){
		if(i==7) continue;
		s[++q]=i;
		dfs(t+1);
		q--;
	}
}
signed main(){
	//freopen("number.in","r",stdin);
	//freopen("number.out","w",stdout);
	cin>>n;
	while(n){
		p++;
		cnt=0;
		while(cnt+k[p]+1<=n){
			k[p]++;
			cnt+=k[p];
			ans[p]+='7';
		}
		n-=cnt;
	}
	dfs(0);
	for(int i=1;i<=p;i++){
		cout<<ans[i];
		if(i<p) cout<<www[i];
	}
	return 0;
}
```

---

### 题解 9：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：mahaorui2012（UID 923953）
- 发布时间：2026-01-09 19:54
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/f80temm1

## 思路
因为这里位向右对齐，所以区间信息转后缀信息。

$s_i=s_{i+1}+10^{n-i}a_i$，则 $f[l,r]=(s_r-s_{l-1})\div 10^{r-l+1}$，又因为 $(10,7)=1$，$7|f[l,r]$ 等价于 $7|s_r-s_{l-1}$。

因此只需要知道需要有多少个 $s_j\equiv m\pmod 7$。这是容易的，因为令 $cnt_i$ 是最大的 $\frac{cnt_i(cnt_i-1)}{2}\leq n$，则会使 $n\leftarrow O(\sqrt n)$。

具体地，从后往前构造，设当前在从右往左第 $i$ 位，插入的所有数 $s_k=j$。每次先插入一个 $(-10^{i-1})^{-1}\pmod 7$，然后再插入 $cnt_j-1$ 个 $7$。注意需要不在第一个插入余数为 $0$ 的部分，且需少插入一个，因为空串 $s_0=0$。

## AC CODE
```cpp
#include <iostream>
#include <stack>
using namespace std;

int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);

	int n;
	cin>>n;
	stack<int> stk;
	int ins=6;
	for(int i=6;i>=0;--i){
		int s=0;
		while(s*(s+1)/2<=n){
			++s;
		}--s;
		n-=s*(s+1)/2;
		if(i==0) --s;
		if(s>0){
			if(i!=0) stk.push(ins);
			ins*=5;ins=(ins%7+7)%7;
			for(int i=1;i<=s;++i){
				stk.push(7);
				ins*=5;ins=(ins%7+7)%7;
			}
		}
	}while(!stk.empty()){
		cout<<stk.top();
		stk.pop();
	}
	return 0;
}
```

---

### 题解 10：题解：AT_arc129_c [ARC129C] Multiple of 7

- 作者：ACehomoxue（UID 729457）
- 发布时间：2026-09-09 20:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lwoenawn

考虑用 `7777a7777b777...77..` 的形式拼起来，那么一段长度为 $n$ 的 `777..77` 对答案的贡献就为 $\frac {n(n + 1)} 2$，那么直接拼即可。但是对于中间的连接的数字 `a`、`b` 是不能产生贡献的，一直给他们赋随机值直到合法即可。

[code](https://atcoder.jp/contests/arc129/submissions/79075948)

---

### 题解 11：丸子什么时候回来？

- 作者：NightDiver（UID 985711）
- 发布时间：2024-11-20 21:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/qzzzk81b

首先我们看到了要求是 $7$ 的倍数，那么典中典的转化就是转化为 $x \equiv 0 \pmod {7}$。

区间问题不好考虑，考虑采用差分（注意这个题目你要差分的话，是后缀的差，这样最低位才对齐）。

也就是说，对于一个后缀 $i$，它的贡献是 $\sum\limits_{j>i} [suf_i \equiv suf_j \pmod 7]$。

进一步地，设 $c_i$ 为 $\sum\limits_{j \in [1,|s|]} [suf_j \equiv i \pmod {7}]$，要求即为 $\sum\limits_{i \in [0,7)} \frac {c_i (c_i - 1)} {2} = n \iff \sum\limits_{i \in [0,7)} c_i (c_i - 1) = 2n$。

也就是我们有 $7$ 个形如 $x(x-1)$ 的数，要求凑出 $2\times 10^6$ 内的所有偶数。

考虑一次 $n \leftarrow n - \lfloor \sqrt n \rfloor(\lfloor \sqrt n \rfloor - 1)$，会使 $n$ 变为 $\sqrt n$ 量级，相当于取对数后指数除以二，大概可行。

首先我们有粗略估计，使用上文方法减小至小范围后，搜索或者脑内构造。

精细考虑太麻烦，我们使用高科技，[链接](https://www.desmos.com/calculator/dnugvt06tf)，尝试发现嵌套 $4$ 层，剩下 $3$ 次一定可以凑出 $12$ 内所有偶数。

代码细节：天然存在一个余数为 $0$ 的，所以 $c_0$ 得减一。

[代码在这里](https://www.cnblogs.com/TongKa/p/18559380)

---

