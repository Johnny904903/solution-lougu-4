# AT_abc008_3 [ABC008C] コイン

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc008_3

## 题目描述

高桥君有 $N$ 枚可以区分正反面的硬币。每枚硬币的大小不同，每枚硬币上都写有一个正整数。

他将这些硬币随机（所有 $N!$ 种排列出现的概率相同）排成一行。然后，执行以下操作：

1. 将所有硬币翻到正面朝上。
2. 从左到右依次处理每一枚硬币，对于当前正在看的硬币，找到其右侧（不包括自身）所有硬币中，硬币上所写整数是当前硬币上整数的倍数的那些硬币，将它们全部翻面。

高桥君想知道，操作结束后正面朝上的硬币数量的期望值。

请你帮高桥君编写程序，计算这个期望值。

## 输入格式

输入通过标准输入给出，格式如下：

> $N$  
> $C_1$  
> $C_2$  
> $\vdots$  
> $C_N$

- 第 $1$ 行为一个整数 $N$，表示硬币的数量，$1 \leq N \leq 100$。
- 接下来的 $N$ 行，第 $i$ 行为一个整数 $C_i$，表示第 $i$ 枚硬币上写的正整数，$1 \leq C_i \leq 10^9$。

## 输出格式

输出操作结束后正面朝上的硬币数量的期望值。绝对误差或相对误差不超过 $10^{-6}$ 即可。输出末尾需换行。

## 样例

### 样例输入 #1

```text
3
2
4
8
```

### 样例输出 #1

```text
2.166666666667
```

### 样例输入 #2

```text
4
5
5
5
5
```

### 样例输出 #2

```text
2.000000000000
```

### 样例输入 #3

```text
5
2
3
2
6
12
```

### 样例输出 #3

```text
3.100000000000
```

## 提示

## 部分分

本题设置了部分分。

- 对于满足 $N \leq 8$ 的数据集 1，答对可得 $99$ 分。
- 对于无额外限制的数据集 2，答对可再得 $1$ 分，满分 $100$ 分。

## 样例解释 1

硬币上从小到大分别写着 $2$、$4$、$8$。例如，在 $3!$ 种排列中，若硬币按大小升序排列，则操作如下：

1. 初始时，所有硬币正面朝上，状态为 $[\text{正}, \text{正}, \text{正}]$。
2. 接着，在左起第 $2$ 个及其右侧的硬币中，查找写有 $2$ 的倍数的硬币。左起第 $2$ 个和第 $3$ 个硬币满足条件，将它们翻面，状态变为 $[\text{正}, \text{反}, \text{反}]$。
3. 然后，在左起第 $3$ 个及其右侧的硬币中，查找写有 $4$ 的倍数的硬币。只有左起第 $3$ 个硬币满足条件，将其翻面，状态变为 $[\text{正}, \text{反}, \text{正}]$。

硬币正反变化如下图所示，白色为正面，黑色为反面。  
![](http://abc008.contest.atcoder.jp/img/abc/008/3-1.png)

对于全部 $3! = 6$ 种排列，每种排列下最终状态如下图所示。  
![](http://abc008.contest.atcoder.jp/img/abc/008/3-2.png)

因此，期望值为 $13/6 = 2.16666666666\ldots$。

## 样例解释 2

无论排列顺序如何，最终状态总是 $[\text{正}, \text{反}, \text{正}, \text{反}]$。

由 ChatGPT 4.1 翻译

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：AT_abc008_3 [ABC008C] コイン

- 作者：qwerty12346（UID 760708）
- 发布时间：2023-05-27 20:33
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/sb23h5f9

# [题目传送门](https://www.luogu.com.cn/problem/AT_abc008_3)

## 题意

这题就是求最后所朝上硬币的数量的期望值是多少，并保留 $12$ 位小数。

## 思路

先求概率公式，得出其为 $(sum÷2+1)÷(sum+1)$ 注意要强制转换为 double 类型。在用循环求 $a_{i}$ 的因子个数就可以了。就是循环找到一个 $a_{i}$ 的因子就加一，找完在用一个刚刚求出的概率公式，最后在输出记录期望值的变量就行了（记得要保留 $12$ 位小数）。

### 代码
```
#include<bits/stdc++.h>
using namespace std;
int n,a[10005];
double ret;
int main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>a[i];
    for(int i=1;i<=n;i++)//求因子个数
    {
        int sum=0;
        for(int j=1;j<=n;j++)if(i!=j&&!(a[i]%a[j]))sum++;
        ret+=(double)(sum/2+1)/(sum+1);//概率公式
    }
    printf("%.12lf\n",ret);
    return 0;
}
```

---

### 题解 2：[ABC008C] コイン 题解

- 作者：scp020（UID 553625）
- 发布时间：2023-06-25 21:50
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/x9pt1doc

# [ABC008C] コイン

一道有趣的期望题。

## 解法

题中给出 $n$ 枚硬币，每枚硬币上都有一个正整数，记作 $a_i$。下面为了方便叙述，我们将 $n$ 个硬币进行标号，依次为 $1$ 到 $n$。

现在要将这 $n$ 枚硬币进行全排列，共有 $n!$ 种排列方法，求出全部翻转后最终正面朝上（初始状态是全部正面朝上）的硬币数量的期望值（输出浮点数）。翻转规则如下：

- 从最左端开始向右逐个扫过。

- 当扫到第 $i$ 个硬币时，我们将第 $i$ 个硬币右侧且硬币上的数字是 $a_i$ 倍数的硬币进行一次翻转。

注意：本题要注意整数和浮点数间的转换。

### 部分分解法

对于 $1 \le n \le 8$ 的情况，我们可以全排列出所有情况，对于每一种情况暴力翻转，求出每种情况硬币正面朝上的数量，从而算出所有情况硬币正面朝上的数量的总和，除以 $n!$ 浮点数输出期望即可。

### 满分解法

考虑到有一个点的数据范围是 $1 \le n \le 100$，这种暴力的做法是不能得到满分的。考虑到我们正在对每种排列情况进行计数，我们可以换一个计数方式，即考虑每个硬币在所有情况中正面朝上的概率的总和。

观察样例我们可以得到：对于编号为 $i$ 的硬币，能使之翻转的硬币只能是 $a_i$ 的约数所在的硬币。所以如果对于 $a_j \nmid a_i$，在任意排列中无论编号为 $j$ 的硬币在编号为 $i$ 的硬币的任何方向，都不会影响编号为 $i$ 的硬币的翻转情况。所以我们在计数编号为 $i$ 的硬币时可以忽略这些不是该硬币约数的硬币。现在即求对于编号为 $i$ 的硬币和它的 $x_i$ 个约数，在这 $x_i +1$ 个数的全排列中有多少种情况编号为 $i$ 的硬币在这列数中排在第奇数位（即该数前面有偶数个约数）的概率。对于编号为 $i$ 的硬币，计算公式为：$\dfrac{ x_i! \times \lfloor x_i / 2 + 1 \rfloor }{ (x_i + 1)! } = \dfrac{ \lfloor x_i / 2 + 1 \rfloor }{ x_i + 1 } $，解释如图：

![](https://cdn.luogu.com.cn/upload/image_hosting/wrmgooug.png)

###   代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,a[110];
double ans;
int main()
{
	cin>>n;
	for(int i=1;i<=n;i++) cin>>a[i];
	for(int i=1,cnt=0;i<=n;i++,cnt=0)
	{
		for(int j=1;j<=n;j++) if(a[i]%a[j]==0) cnt++;
		cnt--;//把自己排除
		ans+=(cnt/2+1)*1.0/(cnt+1);
	}
	cout<<fixed<<setprecision(6)<<ans<<endl;//注意，因为这道题是早期 AT 的题，最后一定要多输出一个空格
	return 0;
}
```

---

### 题解 3：AT900题解

- 作者：its_mygo（UID 384596）
- 发布时间：2021-04-28 13:19
- 点赞：7
- 原文链接：https://www.luogu.com.cn/article/tplva8yw

依次遍历每枚硬币。对于一枚硬币，找出它的所有约数的硬币（但是不包括它本身）。可以用以下代码来实现找约数：
```cpp
for(int i=1;i<=n;++i){
	int v=0;//v为约数个数
	for(int j=1;j<=n;++j)if(j!=i&&p[i]%p[j]==0)++v;
}
```
这枚硬币最终能正面朝上的概率是恰好这 $v$ 枚硬币有偶数枚在它左边。可以理解为这 $v+1$ 枚硬币随机排序，此枚硬币恰好排在奇数位置上的概率，为：$(\left\lfloor\dfrac{v}{2}\right\rfloor+1)/(v+1)$

只要将答案加上这个数。遍历完后的答案就是题目所求
```cpp
ans+=(double)(int)(v/2+1)/(v+1);
```

---

### 题解 4：AT_abc008_3 [ABC008C] コイン

- 作者：inhuman（UID 749040）
- 发布时间：2023-01-05 09:37
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/mzi371vh

这题明显是求概率的。

爆搜固然可以过样例（~~也许只能过样例~~）。因为它求整体概率，所以这题可以求出每个数字朝上的概率，最后再加起来。

对于每个数可以字先找出能翻转它的数（就是它的因数）的个数，设个数有 $add$ 个，这个数最终能朝上的概率就是有偶数个在左边，我们先只看这 $add$ 个数（因为这个数的概率只与这 add 个数有关）。总个数是 $add+1$ 个，左边个数只有偶数或奇数个，所以正面朝上个数就有 $add/2+1$ 个，$+1$ 是它在最前面的可能，所以这个数朝上的概率就是（$\lfloor add/2 \rfloor+1$ ）$/(add+1)$。

### 答案一定要换行！！！

下面就是代码了。

```cpp
#include<bits/stdc++.h>
#define rint register int
using namespace std;
int n,a[110];
double ans;
int main()
{
    cin>>n;
    for(rint i=1;i<=n;++i)
        cin>>a[i];
    for(rint i=1;i<=n;++i)
    {
        int add=0;
        for(rint q=1;q<=n;++q)
            if(q!=i && a[i]%a[q]==0)//找它的因数
                ++add;
        ans+=(double)(int)(add/2+1)/(add+1);//概率式子
    }
    printf("%.12lf\n",ans);
}
```

---

### 题解 5：AT_abc008_3 [ABC008C] コイン 题解

- 作者：Walter_Fang（UID 609249）
- 发布时间：2023-07-09 19:39
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/1p5sr3tq

## 大致题意

打乱 $n$ 枚硬币，从左到右，将每个硬币右边所有是它的倍数的硬币翻面，求出最终所有硬币全部朝上的期望值，保留 12 位小数。

## 解析

对于一枚硬币，先找出能翻转它的硬币**（即它的因数）**的个数，若个数有 $x$ 个，这枚硬币最终能朝上的概率就是有偶数个硬币在左边的概率。

我们看这 $x$ 个数。总个数是 $x+1$，正面朝上个数是 $x\div 2+1$，所以这枚硬币朝上的概率就是 $(x\div 2+1)\div(x+1)$。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,i,j,s,a[110];
double ans;
int main(){
    cin>>n;
    for(i=1;i<=n;i++)cin>>a[i];
    for(i=1;i<=n;i++){
        s=0;
        for(j=1;j<=n;j++)
            if(i!=j&&!(a[i]%a[j]))
                s++;
        ans+=(double)(s/2+1)/(s+1);
    }
    printf("%.12lf\n",ans);
}
```

---

### 题解 6：AT_abc008_3 [ABC008C] コイン 题解

- 作者：Walter_Fang（UID 609249）
- 发布时间：2023-05-15 21:10
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/4bawtafp

看到求期望值，想到求概率。

因为求总体的概率，所以求出每个数字朝上的概率相加是一种正解思路。

对于一个数 $x$ ，只有它的因数可以将其反转。那么它最后朝上的概率就是左边有偶数个数的情况。看这 $x$ 个数，总个数是 $x+1$ 个，左边个数只有偶数或奇数个，所以有 $x/2+1$ 个数正面朝上， $x+1$ 是它的第一个可能，所以它朝上的概率就是 ($\left \lfloor x/2 \right \rfloor +1) / (x+1) $ 。

因为精确到了小数点后 12 位，所以要使用 `double` 类型。

代码如下（AT题目输出后记得加换行）：

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,i,j,s,a[110];
double ans;
int main(){
    cin>>n;
    for(i=1;i<=n;i++)cin>>a[i];
    for(i=1;i<=n;i++){
        s=0;
        for(j=1;j<=n;j++)
            if(i!=j&&!(a[i]%a[j]))
                s++;
        ans+=(double)(s/2+1)/(s+1);
    }
    printf("%.12lf\n",ans);
}
```

---

### 题解 7：题解AT_abc008_3

- 作者：shaozhehan（UID 694118）
- 发布时间：2023-02-08 16:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/mhao9tt4

[原题链接](https://www.luogu.org/problemnew/show/AT_abc008_3)

[Atcoder 链接](https://atcoder.jp/contests/abc008/tasks/abc008_3)

这个题目一看就是一个概率数学问题。

我们可以先统计出对于每一个数在整个序列中约数出现的个数，若这一个数是从左到右第 $i$ 个，则每一个数在整个序列中约数出现的个数令为 $a\pod i$。

然后将每个硬币右边的所有硬币翻面，就等价于若一个硬币是从左到右第 $b$ 个，每个硬币被翻 $a\pod b$ 次。如果要让这个硬币在最终状态下仍正面向上，它必须被翻偶数次，也就是 $a\pod b\equiv0\pmod2$。

若一枚硬币是从左到右第 $i$ 个，这一枚硬币在最终状态下仍证明朝上的概率为 $P$，即满足条件的排列个数可以先把自己排好，再排其他 $a\pod i$ 个数，可得到：

$P=\dfrac{(1+\lfloor\frac{a\pod i}{2}\rfloor)A_{a\pod i}^{a\pod i}}{A_{a\pod i+1}^{a\pod i+1}}=\dfrac{1+\lfloor\frac{a\pod i}{2}\rfloor}{a\pod i+1}$

至此，盛金公式推出来了，拿一个变量 $sum$ 把所有 $P$ 加起来就行了。

上代码：
```cpp
#include <iomanip>
#include <iostream>
using namespace std;

int a[101];

int main(){
    cin.tie(0);
    cout.tie(0);
    ios::sync_with_stdio(false);//cin cout加速
    int n;
    cin >> n;
    for (int i = 1; i <= n; i++){
        cin >> a[i];
    }
    double ans = 0;//注意：开双精度浮点类型的！
    for (int i = 1; i <= n; i++){
        int cnt = 0;
        for (int j = 1; j <= n; j++){
            if (i != j && a[i] % a[j] == 0){
                cnt++;
            }
        }
        ans += 1.0 * (int)(cnt / 2.0 + 1.0) / (cnt + 1.0);
    }
    cout << fixed << setprecision(12) << ans << "\n";
    return 0;
}
```

---

